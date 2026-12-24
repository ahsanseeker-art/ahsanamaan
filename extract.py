with open('generate_index.py', 'r', encoding='utf-8') as f:
    text = f.read()

start_marker = 'html_content = """'
start = text.find(start_marker) + len(start_marker)
end = text.rfind('"""')

html = text[start:end]
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Extracted successfully, length:", len(html))
