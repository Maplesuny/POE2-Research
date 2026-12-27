"""Export a redacted research snapshot from a freshly imported PoB XML and API response.

Usage: python scripts/export_character_snapshot.py --xml PATH --api PATH
       --tree PATH --captured-at 2026-12-21T10:42:29+08:00 --output-dir PATH
No API requests or credential access. The original inputs remain local.
"""

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


ITEM_FIELDS = (
    'name', 'typeLine', 'baseType', 'rarity', 'ilvl', 'identified', 'corrupted',
    'fractured', 'forgemarked', 'mirrored', 'desecrated', 'duplicated', 'mutated',
    'properties', 'requirements',
    'weaponRequirements', 'supportGemRequirements', 'sockets', 'gemSockets',
    'socket', 'inventoryId', 'x', 'y', 'support', 'iconTierText', 'secDescrText',
    'descrText', 'flavourText', 'gemTabs', 'enchantMods', 'implicitMods',
    'explicitMods', 'fracturedMods', 'craftedMods', 'desecratedMods', 'runeMods',
    'bondedMods', 'veiledMods', 'sanctifiedMods', 'utilityMods', 'scourgeMods',
)


def safe_item(item):
    result = {key: item[key] for key in ITEM_FIELDS if key in item}
    # Modifier IDs are game-data identifiers; unique item and account IDs are excluded.
    result['modifiers'] = {
        kind: [{'definition': mod.get('id'), 'stats': mod.get('stats', {})}
               for mod in mods]
        for kind, mods in item.get('mods', {}).items() if isinstance(mods, list)
    }
    result['socketedItems'] = [safe_item(child) for child in item.get('socketedItems', [])]
    if 'grantedSkills' in item:
        result['grantedSkills'] = [{key: value for key, value in skill.items() if key != 'icon'}
                                   for skill in item['grantedSkills']]
    return result


def clean_markup(value):
    return re.sub(r'\[([^\[\]|]+)(?:\|([^\[\]]+))?\]',
                  lambda m: m.group(2) or m.group(1), str(value))


def properties(item):
    return {clean_markup(prop['name']): ', '.join(clean_markup(v[0]) for v in prop['values'])
            for prop in item.get('properties', []) if prop.get('values')}


def modifier_text(modifier):
    if isinstance(modifier, dict):
        return clean_markup(modifier.get('description', str(modifier)))
    return clean_markup(modifier)


def bow_damage(item):
    props = properties(item)
    if not any(clean_markup(p['name']) == 'Bow' for p in item.get('properties', [])):
        return None
    aps = float(props['Attacks per Second'])
    components = {}
    for kind in ('Physical', 'Fire', 'Cold', 'Lightning', 'Chaos', 'Elemental'):
        value = props.get(kind + ' Damage')
        if value:
            numbers = re.findall(r'\d+(?:\.\d+)?', value)
            if len(numbers) == 2:
                low, high = map(float, numbers)
                components[kind] = {'min': low, 'max': high, 'dps': round((low + high) / 2 * aps, 2)}
    elemental = sum(entry['dps'] for kind, entry in components.items()
                    if kind in ('Fire', 'Cold', 'Lightning'))
    if not elemental and 'Elemental' in components:
        elemental = components['Elemental']['dps']
    physical = components.get('Physical', {}).get('dps', 0)
    chaos = components.get('Chaos', {}).get('dps', 0)
    return {'attacks_per_second': aps, 'damage_components': components,
            'physical_dps': physical, 'elemental_dps': round(elemental, 2),
            'chaos_dps': chaos, 'total_dps': round(physical + elemental + chaos, 2)}


LUA_DATA_TOKEN = re.compile(r'\s*("(?:\\.|[^"\\])*"|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|[A-Za-z_][A-Za-z_0-9]*|[{}\[\]=,])')


def parse_lua_data_table(text):
    """Parse PoB's generated, explicitly keyed Lua data tables without executing Lua."""
    tokens = []
    position = 0
    while position < len(text):
        match = LUA_DATA_TOKEN.match(text, position)
        if not match:
            if not text[position:].strip():
                break
            raise ValueError(f'Unsupported tree table syntax at offset {position}')
        tokens.append(match.group(1))
        position = match.end()
    current = 0

    def take(expected=None):
        nonlocal current
        if current >= len(tokens):
            raise ValueError('Unexpected end of tree data')
        token = tokens[current]
        current += 1
        if expected is not None and token != expected:
            raise ValueError(f'Expected {expected}, got {token}')
        return token

    def scalar(token):
        if token.startswith('"'):
            return json.loads(token)
        if token == 'true':
            return True
        if token == 'false':
            return False
        if token == 'nil':
            return None
        if re.match(r'^-?\d', token):
            return float(token) if '.' in token or 'e' in token.lower() else int(token)
        return token

    def table():
        take('{')
        values = {}
        while tokens[current] != '}':
            if tokens[current] == '[':
                take('[')
                key = scalar(take())
                take(']')
            else:
                key = take()
            take('=')
            value = table() if tokens[current] == '{' else scalar(take())
            if key in values:
                raise ValueError(f'Duplicate key in tree table: {key}')
            values[key] = value
            if tokens[current] == ',':
                take(',')
        take('}')
        return values

    result = table()
    if current != len(tokens):
        raise ValueError('Unexpected trailing tokens in tree table')
    return result


def tree_section(tree_text, name):
    match = re.search(r'(?ms)^\t' + re.escape(name) + r'=(\{\n.*?^\t\}),?$', tree_text)
    if not match:
        raise ValueError(f'PoB tree is missing the {name} table')
    return parse_lua_data_table(match.group(1))


def json_tree_table(value):
    """Use arrays for numbered Lua lists and dictionaries for named or sparse tables."""
    if not isinstance(value, dict):
        return value
    if value and set(value) == set(range(1, len(value) + 1)):
        return [json_tree_table(value[index]) for index in range(1, len(value) + 1)]
    return {str(key): json_tree_table(item) for key, item in value.items()}


def parse_tree(tree_text):
    raw_nodes = tree_section(tree_text, 'nodes')
    groups = tree_section(tree_text, 'groups')
    if not raw_nodes or any(node.get('skill') != node_id for node_id, node in raw_nodes.items()):
        raise ValueError('PoB node IDs are missing or inconsistent')
    neighbors = {node_id: set() for node_id in raw_nodes}
    for node_id, node in raw_nodes.items():
        for connection in node.get('connections', {}).values():
            target = connection['id']
            neighbors[node_id].add(target)
            if target in neighbors:
                neighbors[target].add(node_id)
    nodes = {}
    for node_id, node in raw_nodes.items():
        definitions = json_tree_table(node)
        definitions['stats'] = list(node.get('stats', {}).values())
        definitions['connections'] = [json_tree_table(connection) for connection in node.get('connections', {}).values()]
        group = groups.get(node['group'], {})
        nodes[node_id] = {'name': node.get('name', ''),
            'stats': definitions['stats'], 'notable': node.get('isNotable', False),
            'keystone': node.get('isKeystone', False), 'jewel_socket': node.get('isJewelSocket', False),
            'ascendancy': node.get('ascendancyName'), 'adjacent_ids': sorted(neighbors[node_id]),
            'group_position': {'x': group.get('x'), 'y': group.get('y')},
            'definition': definitions}
    metadata = {'source': 'PoB TreeData tree.lua', 'sha256_utf8_text': hashlib.sha256(tree_text.encode('utf-8')).hexdigest(),
                'node_count': len(nodes), 'groups': {str(key): json_tree_table(group) for key, group in groups.items()},
                'classes': json_tree_table(tree_section(tree_text, 'classes')),
                'constants': json_tree_table(tree_section(tree_text, 'constants')),
                'jewel_slots': json_tree_table(tree_section(tree_text, 'jewelSlots'))}
    return nodes, metadata


def load_localizations(index_path, definitions):
    if not index_path or not index_path.exists():
        return {}
    localizations = {}
    for line in index_path.read_text(encoding='utf-8-sig').splitlines():
        if not re.match(r'^\|\s*\d+\s*\|', line):
            continue
        cells = [part.strip() for part in re.split(r'(?<!\\)\|', line)[1:-1]]
        if len(cells) != 5:
            raise ValueError('Unexpected localized node index table format')
        node_id = int(cells[0])
        if node_id not in definitions:
            continue
        # Only retain the translation if the English name corresponds to the same node.
        english = definitions[node_id]['name']
        if not english or english not in cells[1]:
            continue
        index_neighbors = {int(value) for value in re.findall(r'\d+', cells[4])}
        if index_neighbors != set(definitions[node_id]['adjacent_ids']):
            continue
        entry = {'name_display': cells[1],
                 'name_translated': '繁中待核對' not in cells[1],
                 'options_and_notes_display': cells[3],
                 'source': 'PobTools-zh data-29, prior local PoB index'}
        if all(stat in cells[2].replace('\\|', '|') for stat in definitions[node_id]['stats']):
            entry['stats_display'] = cells[2]
        else:
            entry['stats_translation_pending'] = True
        localizations[node_id] = entry
    return localizations


def make_snapshot(character, root, tree_text, captured_at, pob_version, localized_index=None):
    build = root.find('Build')
    if character['name'] != 'Nicksunny' or int(build.get('level')) != character['level']:
        raise ValueError('PoB and API character/level do not match Nicksunny')
    spec = root.find('Tree/Spec')
    if spec is None:
        raise ValueError('PoB passive tree missing')
    stats = {s.get('stat'): float(s.get('value')) for s in build.findall('PlayerStat')}
    official_passives = character['passives']
    overrides = official_passives.get('skill_overrides', {})
    pob_ids = {int(s) for s in spec.get('nodes', '').split(',') if s}
    api_ids = set(official_passives.get('hashes', []))
    definitions, tree_metadata = parse_tree(tree_text)
    localizations = load_localizations(localized_index, definitions)
    if not definitions:
        raise ValueError('Unable to parse passive tree definitions')
    passives = []
    for node_id in sorted(set(definitions) | pob_ids | api_ids):
        definition = definitions.get(node_id, {})
        override = overrides.get(str(node_id), {})
        passives.append(dict(definition, id=node_id,
            name=override.get('name', definition.get('name', '未解析')),
            stats=override.get('stats', definition.get('stats', [])),
            api_allocated=node_id in api_ids, pob_allocated=node_id in pob_ids,
            in_pob_tree=node_id in definitions, localization=localizations.get(node_id),
            override={key: override[key] for key in ('name', 'stats', 'isFree', 'grantedDexterity',
                      'grantedStrength', 'grantedIntelligence') if key in override}))
    equipment = []
    for item in character['equipment']:
        entry = safe_item(item)
        damage = bow_damage(item)
        if damage:
            entry['weapon_dps'] = damage
        equipment.append(entry)
    groups = []
    for skill in root.findall('Skills/SkillSet/Skill'):
        group = {key: value for key, value in skill.attrib.items()}
        group['gems'] = [dict(gem.attrib) for gem in skill.findall('Gem')]
        groups.append(group)
    active_skill_index = int(build.get('mainSocketGroup', '1')) - 1
    active_skill = groups[active_skill_index]['gems'][0]['nameSpec'] if 0 <= active_skill_index < len(groups) and groups[active_skill_index]['gems'] else None
    official_skills = [safe_item(skill) for skill in character['skills']]
    missing = sorted({item['typeLine'] for item in official_skills} -
                     {gem['nameSpec'] for group in groups for gem in group['gems']})
    missing_supports = []
    for skill in official_skills:
        group = next((g for g in groups if g['gems'] and g['gems'][0].get('nameSpec') == skill['typeLine']), None)
        if group:
            imported_supports = {gem['nameSpec'] for gem in group['gems'][1:]}
            missing_supports.extend({'skill': skill['typeLine'], 'support': support['typeLine']}
                                    for support in skill['socketedItems'] if support['typeLine'] not in imported_supports)
    config = [{key: value for key, value in element.attrib.items()}
              for element in root.findall('Config/ConfigSet/Input') + root.findall('Config/ConfigSet/Placeholder')]
    # Link jewel positions to passive node IDs using the PoB socket mapping and names.
    pob_items = {item.get('id'): (item.text or '').strip().splitlines()[1:3] for item in root.findall('Items/Item')}
    jewel_slots = []
    for sock in spec.findall('Sockets/Socket'):
        jewel_slots.append({'node_id': int(sock.get('nodeId')), 'item': pob_items.get(sock.get('itemId'), [])})
    return {'schema_version': 2, 'captured_at': captured_at.isoformat(),
            'character': {'name': character['name'], 'level': character['level'],
                          'class': build.get('className'), 'ascendancy': build.get('ascendClassName'),
                          'league': character['league'], 'game_version': character['metadata']['version']},
            'pob': {'version': pob_version, 'tree_version': spec.get('treeVersion'), 'main_skill': active_skill,
                    'weapon_set': root.find('Items').get('weaponSet'), 'stats': stats,
                    'configuration': config, 'skill_groups': groups},
            'equipment': equipment, 'jewels': [safe_item(item) for item in character['jewels']],
            'skills': official_skills, 'passives': {'nodes': passives, 'tree': tree_metadata,
                    'localized_node_records': len(localizations),
                    'translated_node_names': sum(entry['name_translated'] for entry in localizations.values()),
                    'allocated_node_ids': sorted(api_ids | pob_ids),
                    'api_count': len(api_ids), 'pob_count': len(pob_ids),
                    'api_only_ids': sorted(api_ids - pob_ids), 'pob_only_ids': sorted(pob_ids - api_ids),
                    'specialisations': official_passives.get('specialisations', {}),
                    'quest_stats': official_passives.get('quest_stats', []),
                    'jewel_slots': jewel_slots, 'jewel_data': official_passives.get('jewel_data', {})},
            'limitations': {'missing_pob_skills': missing, 'missing_pob_supports': missing_supports,
                            'pob_stats_are_modelled': True,
                            'quest_rewards_configuration_may_be_incomplete': True}}


LABELS = {'Life': '生命', 'EnergyShield': '能量護盾', 'Armour': '護甲', 'Evasion': '閃避值',
          'EvadeChance': '閃避率 (%)', 'PhysicalDamageReduction': '物理傷害減免 (%)',
          'EffectiveBlockChance': '格擋率 (%)', 'EffectiveSpellBlockChance': '法術格擋率 (%)',
          'DeflectionRating': '偏斜值', 'DeflectChance': '偏斜率 (%)', 'FireResist': '火焰抗性 (%)',
          'ColdResist': '冰冷抗性 (%)', 'LightningResist': '閃電抗性 (%)', 'ChaosResist': '混沌抗性 (%)',
          'Spirit': '精魂', 'SpiritUnreserved': '未保留精魂', 'Mana': '魔力', 'Str': '力量',
          'Dex': '敏捷', 'Int': '智慧', 'TotalEHP': '有效生命池', 'TotalDPS': '技能命中 DPS',
          'PoisonDPS': '中毒 DPS', 'CombinedDPS': '技能合計 DPS', 'HitChance': '命中率 (%)'}


def table_cell(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')


def markdown(snapshot, json_name):
    character = snapshot['character']
    pob = snapshot['pob']
    passives = snapshot['passives']
    date = snapshot['captured_at'][:10]
    lines = ['---', f'title: "Nicksunny Lv{character["level"]} 角色快照"',
             f'game_version: "{character["game_version"]}"', f'tested_at: "{date}"',
             f'last_updated: "{date}"', 'status: unverified', 'author: "Codex"',
             'tags: [character-snapshot, pathfinder, pob]', 'related_files: []',
             f'raw_data: ["{json_name}"]', '---', '',
             f'# Nicksunny Lv{character["level"]} 角色快照', '',
             f'台灣時間 {snapshot["captured_at"]}。角色 {character["class"]} / {character["ascendancy"]}，聯盟 {character["league"]}。', '',
             '## 測試目的', '', '保存當次官方角色匯入及 PoB 計算狀態，供每日成長比較。', '',
             '## 測試條件與方法', '', f'- 版本 {character["game_version"]}，PoB {pob["version"]}，天賦盤 {pob["tree_version"]}。',
             f'- 本次重新匯入官方角色一次，PoB 主技能為 {pob["main_skill"]}，計算武器組 {pob["weapon_set"]}。',
             '- 物品面板資料取自官方回應。武器 DPS 以平均傷害乘每秒攻擊次數計算。', '',
             '## 原始結果（PoB 模擬）', '', '| 項目 | 數值 |', '|---|---:|']
    for key, label in LABELS.items():
        if key in pob['stats']:
            lines.append(f'| {label} | {pob["stats"][key]:,.2f} |')
    lines += ['', '## 武器 DPS（物品面板）', '', '| 武器欄 | 裝備 | 攻速 | 物理 DPS | 元素 DPS | 混沌 DPS | 總 DPS |', '|---|---|---:|---:|---:|---:|---:|']
    for item in snapshot['equipment']:
        if 'weapon_dps' in item:
            dps = item['weapon_dps']
            lines.append(f'| {item.get("inventoryId")} | {item.get("name")} {item["typeLine"]} | {dps["attacks_per_second"]} | {dps["physical_dps"]:.2f} | {dps["elemental_dps"]:.2f} | {dps["chaos_dps"]:.2f} | {dps["total_dps"]:.2f} |')
    lines += ['', '## 所有裝備及珠寶', '']
    for item in snapshot['equipment'] + snapshot['jewels']:
        lines += [f'### {item.get("inventoryId", "")} — {item.get("name", "")} {item["typeLine"]}'.replace('  ', ' '), '',
                  f'- 物品等級 {item.get("ilvl", "未提供")}。品質、傷害、防禦及其他面板值如下。']
        for name, value in properties(item).items():
            lines.append(f'- {name} — {value}')
        for key, value in item.items():
            if key.endswith('Mods') and isinstance(value, list):
                for mod in value:
                    lines.append(f'- {key} — {modifier_text(mod)}')
        for granted in item.get('grantedSkills', []):
            lines.append('- 裝備技能 — ' + ', '.join(clean_markup(v[0]) for v in granted.get('values', [])))
        for socket in item.get('socketedItems', []):
            mods = '、'.join(modifier_text(mod) for k, v in socket.items() if k.endswith('Mods') and isinstance(v, list) for mod in v)
            lines.append(f'- 插槽 {socket.get("socket", "?")} — {socket["typeLine"]} {mods}'.rstrip())
        lines.append('')
    lines += ['## 技能、等級及輔助寶石（官方）', '', '| 技能 | 等級 | 品質（面板） | 插槽 | 輔助寶石 |', '|---|---|---|---:|---|']
    for skill in snapshot['skills']:
        props = properties(skill)
        supports = ', '.join(s['typeLine'] for s in skill['socketedItems']) or '無'
        lines.append('| ' + ' | '.join(map(table_cell, [skill['typeLine'], props.get('Level', '未提供'), props.get('Quality', '未提供'), len(skill.get('sockets', [])), supports])) + ' |')
    lines += ['', '## 完整天賦樹及昇華', '',
              f'本機 PoB 完整天賦盤共 {passives["tree"]["node_count"]:,} 個節點。JSON 中每個節點都有分配狀態、名稱、效果、相鄰節點、原始連線、類型、群組座標及可用的繁中對照。',
              f'其中 {passives["translated_node_names"]:,} 筆節點名稱已有繁中對照。缺譯或未能核對當前原文的詞綴保留英文。',
              f'官方分配節點數 {passives["api_count"]}，PoB 匯入節點數 {passives["pob_count"]}（含起點、昇華及特殊節點，不能直接視為普通天賦點）。',
              f'完整節點（含未分配）請見 [快照 JSON 的 passives.nodes 與 passives.tree]({json_name})。',
              '1.0 版的完整繁中表格另見 [全天賦盤逐節點索引](../../../../data/processed/POE2-1.0-全天賦盤逐節點索引.md)。',
              '以下列出角色目前已分配的節點，便於查看每日角色成長。', '',
              '| 節點 ID | 名稱 | 類型 | 效果 | 官方 | PoB |', '|---:|---|---|---|---|---|']
    for node in passives['nodes']:
        if not node['api_allocated'] and not node['pob_allocated']:
            continue
        kind = node.get('ascendancy') or ('珠寶插槽' if node.get('jewel_socket') else '核心' if node.get('keystone') else '主要' if node.get('notable') else '一般／特殊')
        localized = node.get('localization') or {}
        display_name = localized.get('name_display', node['name']) if not node['override'] else node['name']
        display_stats = localized.get('stats_display', '、'.join(map(clean_markup, node['stats']))) if not node['override'] else '、'.join(map(clean_markup, node['stats']))
        lines.append('| ' + ' | '.join(map(table_cell, [node['id'], display_name, kind, display_stats, '✓' if node['api_allocated'] else '—', '✓' if node['pob_allocated'] else '—'])) + ' |')
    lines += ['', '## 結論與限制', '', '- PoB 數值屬模型計算，尚未以遊戲面板或實戰核驗。劇情永久獎勵設定可能有缺漏，尤其是精魂與抗性。',
              f'- 官方技能與 PoB 差異：{", ".join(snapshot["limitations"]["missing_pob_skills"]) or "無"}。',
              '- 輔助寶石差異以及角色計算設定、武器組旗標、珠寶位置與天賦覆寫詳見 JSON。',
              '- 原始 PoB XML 及官方角色原始 JSON 已保存在本機歷史備份。', '', '## 結構化資料', '', f'[完整角色快照 JSON]({json_name})', '', f'[原始 PoB XML]({Path(json_name).with_suffix(".xml")})（可直接以 PoB 開啟）', '']
    return '\n'.join(lines)


def snapshot_json(snapshot):
    """Keep large catalogs diffable: one node per line, other data indented."""
    passives = dict(snapshot['passives'])
    nodes = passives.pop('nodes')
    payload = dict(snapshot, passives=passives)
    marker = '"__POB_NODE_CATALOG_PLACEHOLDER__"'
    payload['passives']['nodes'] = '__POB_NODE_CATALOG_PLACEHOLDER__'
    document = json.dumps(payload, ensure_ascii=False, indent=2)
    catalog = '[\n' + ',\n'.join('      ' + json.dumps(node, ensure_ascii=False, separators=(',', ':')) for node in nodes) + '\n    ]'
    if document.count(marker) != 1:
        raise ValueError('Unexpected node catalog placeholder collision')
    return document.replace(marker, catalog) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('xml', 'api', 'tree', 'output-dir'):
        parser.add_argument('--' + key, required=True, type=Path)
    parser.add_argument('--captured-at', required=True, type=dt.datetime.fromisoformat)
    parser.add_argument('--pob-version', default='未確認')
    parser.add_argument('--localized-index', type=Path, default=Path(__file__).resolve().parents[1] / 'data/processed/POE2-1.0-全天賦盤逐節點索引.md')
    args = parser.parse_args()
    if args.captured_at.utcoffset() != dt.timedelta(hours=8):
        parser.error('captured-at must be in Asia/Taipei (+08:00)')
    character = json.loads(args.api.read_text(encoding='utf-8-sig'))['character']
    xml_text = args.xml.read_text(encoding='utf-8-sig')
    if re.search(r'(?i)poesessid|access[_-]?token|refresh[_-]?token|password|api[_-]?key|authorization|cookie', xml_text):
        parser.error('Potential credential marker in XML; inspect the source before syncing')
    snapshot = make_snapshot(character, ET.parse(args.xml).getroot(),
                             args.tree.read_text(encoding='utf-8-sig'), args.captured_at, args.pob_version, args.localized_index)
    stem = args.captured_at.strftime('%Y-%m-%d_%H%M%S') + f'_Lv{character["level"]}'
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / (stem + '.json')
    md_path = args.output_dir / (stem + '.md')
    xml_path = args.output_dir / (stem + '.xml')
    if any(path.exists() for path in (json_path, md_path, xml_path)):
        parser.error('snapshot already exists')
    json_path.write_text(snapshot_json(snapshot), encoding='utf-8')
    md_path.write_text(markdown(snapshot, json_path.name), encoding='utf-8')
    shutil.copyfile(args.xml, xml_path)
    print(json_path, md_path, xml_path, sep='\n')


if __name__ == '__main__':
    main()
