import markdown
import os

md_path = r"C:\Users\Administrator\.gemini\antigravity\brain\c8c20280-5fb5-4033-aaf6-7a30a8e50671\CCS4101_HCI_CAT2_Complete_Assignment.md"
out_dir = r"C:\Users\Administrator\.gemini\antigravity\scratch\csit-redesign"
out_md = os.path.join(out_dir, "CCS4101_HCI_CAT2_Complete_Assignment.md")
out_html = os.path.join(out_dir, "CCS4101_HCI_CAT2_Complete_Assignment.html")

with open(md_path, "r", encoding="utf-8") as f:
    md_content = f.read()

# Save a copy of .md in scratch/csit-redesign
with open(out_md, "w", encoding="utf-8") as f:
    f.write(md_content)

# Convert Markdown to HTML
html_body = markdown.markdown(
    md_content,
    extensions=['tables', 'fenced_code', 'toc', 'attr_list']
)

# Custom HTML Template with modern academic styling & print-to-PDF optimizations
full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CCS 4101 HCI CAT 2 - Complete Assignment Report</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #1B5E20;
            --primary-light: #2E7D32;
            --dark: #1a1a2e;
            --text: #2d3748;
            --text-light: #4a5568;
            --bg-alt: #f8fafc;
            --border: #e2e8f0;
            --accent: #00BCD4;
        }}

        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: var(--text);
            line-height: 1.7;
            background: #f1f5f9;
            padding: 40px 20px;
        }}

        .report-container {{
            max-width: 1000px;
            margin: 0 auto;
            background: #ffffff;
            padding: 60px 80px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
            border: 1px solid var(--border);
        }}

        .print-btn {{
            position: fixed;
            top: 20px;
            right: 20px;
            background: var(--primary);
            color: white;
            padding: 12px 24px;
            border-radius: 8px;
            border: none;
            font-family: 'Outfit', sans-serif;
            font-weight: 600;
            font-size: 0.95rem;
            cursor: pointer;
            box-shadow: 0 4px 12px rgba(27, 94, 32, 0.3);
            transition: all 0.2s ease;
            z-index: 1000;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .print-btn:hover {{
            background: var(--primary-light);
            transform: translateY(-2px);
        }}

        h1 {{
            font-family: 'Outfit', sans-serif;
            color: var(--primary);
            font-size: 2.4rem;
            font-weight: 700;
            margin-top: 40px;
            margin-bottom: 16px;
            border-bottom: 3px solid var(--primary);
            padding-bottom: 8px;
            line-height: 1.25;
        }}

        .report-container > h1:first-of-type {{
            margin-top: 0;
            font-size: 2.8rem;
        }}

        h2 {{
            font-family: 'Outfit', sans-serif;
            color: var(--dark);
            font-size: 1.6rem;
            font-weight: 600;
            margin-top: 36px;
            margin-bottom: 16px;
            border-bottom: 1px solid var(--border);
            padding-bottom: 6px;
        }}

        h3 {{
            font-family: 'Outfit', sans-serif;
            color: var(--primary-light);
            font-size: 1.25rem;
            font-weight: 600;
            margin-top: 28px;
            margin-bottom: 12px;
        }}

        p {{
            margin-bottom: 16px;
            color: var(--text-light);
            font-size: 1rem;
        }}

        ul, ol {{
            margin-bottom: 20px;
            padding-left: 28px;
            color: var(--text-light);
        }}

        li {{
            margin-bottom: 8px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 24px 0;
            font-size: 0.92rem;
            background: #ffffff;
            border-radius: 8px;
            overflow: hidden;
            border: 1px solid var(--border);
        }}

        th {{
            background: var(--primary);
            color: #ffffff;
            font-family: 'Outfit', sans-serif;
            font-weight: 600;
            text-align: left;
            padding: 12px 16px;
        }}

        td {{
            padding: 12px 16px;
            border-bottom: 1px solid var(--border);
            vertical-align: top;
        }}

        tr:nth-child(even) {{
            background: var(--bg-alt);
        }}

        blockquote {{
            background: #eff6ff;
            border-left: 4px solid #3b82f6;
            padding: 16px 20px;
            margin: 24px 0;
            border-radius: 0 8px 8px 0;
            color: #1e40af;
            font-size: 0.95rem;
        }}

        blockquote p {{
            color: inherit;
            margin-bottom: 0;
        }}

        code {{
            font-family: 'JetBrains Mono', monospace;
            background: #f1f5f9;
            color: #0f172a;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.88em;
        }}

        pre {{
            background: #1e293b;
            color: #f8fafc;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 24px 0;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.88rem;
            line-height: 1.6;
        }}

        pre code {{
            background: transparent;
            color: inherit;
            padding: 0;
        }}

        hr {{
            border: none;
            border-top: 1px solid var(--border);
            margin: 40px 0;
        }}

        @media print {{
            body {{
                background: white;
                padding: 0;
            }}
            .report-container {{
                box-shadow: none;
                border: none;
                padding: 0;
                max-width: 100%;
            }}
            .print-btn {{
                display: none;
            }}
            h1 {{
                page-break-before: always;
            }}
            .report-container > h1:first-of-type {{
                page-break-before: avoid;
            }}
            tr, table, blockquote, pre {{
                page-break-inside: avoid;
            }}
        }}

        @media (max-width: 768px) {{
            body {{ padding: 12px; }}
            .report-container {{ padding: 24px; }}
            h1 {{ font-size: 2rem; }}
            h2 {{ font-size: 1.4rem; }}
            table {{ display: block; overflow-x: auto; }}
        }}
    </style>
</head>
<body>

    <button class="print-btn" onclick="window.print()">
        🖨️ Print / Save as PDF
    </button>

    <div class="report-container">
        {html_body}
    </div>

</body>
</html>
"""

with open(out_html, "w", encoding="utf-8") as f:
    f.write(full_html)

print("Conversion complete!")
