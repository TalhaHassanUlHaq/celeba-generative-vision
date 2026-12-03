import json

filepath = r'f:\Spring-2026\dl\PA3\RollNumber_PA3_1A&1B\RollNumber_PA3_1A.ipynb'
try:
    with open(filepath, 'r', encoding='utf-8') as f:
        d = json.load(f)
        
    for i, cell in enumerate(d.get('cells', [])):
        if cell.get('cell_type') == 'code':
            src = ''.join(cell.get('source', []))
            if 'attrs_df' in src or 'partition_df' in src:
                print(f'--- CELL {i} ---')
                lines = src.split('\n')
                for j, line in enumerate(lines):
                    if 'attrs_df' in line or 'partition_df' in line:
                        print(f'{j}: {line}')
except Exception as e:
    print(f"Error: {e}")
