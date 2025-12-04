"""
Generate PDF report from markdown
"""
import markdown
import os

# Read the markdown report
with open('ds_report.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

# Convert to HTML
html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])

# Create styled HTML
styled_html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 0 auto;
            padding: 40px;
            color: #333;
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #2980b9;
            margin-top: 30px;
        }}
        h3 {{
            color: #27ae60;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
        }}
        hr {{
            border: 0;
            height: 1px;
            background: #ddd;
            margin: 30px 0;
        }}
        strong {{
            color: #2c3e50;
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>
"""

# Save HTML version
with open('ds_report.html', 'w', encoding='utf-8') as f:
    f.write(styled_html)

print("✓ Created ds_report.html")

# Try to create PDF using weasyprint
try:
    from weasyprint import HTML
    HTML('ds_report.html').write_pdf('ds_report.pdf')
    print("✓ Created ds_report.pdf")
except Exception as e:
    print(f"Note: Could not create PDF automatically: {e}")
    print("You can convert ds_report.html to PDF using a browser or online tool")
