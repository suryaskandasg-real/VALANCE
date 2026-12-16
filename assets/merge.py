html = open("index.html", encoding="utf-8").read()
css = open("assets/index-Ut9xlv71.css", encoding="utf-8").read()
js = open("assets/index-D2KGP-PO.js", encoding="utf-8").read()

# Remove Netlify-only script and the external links
html = html.replace('<script type="module" crossorigin src="/assets/index-D2KGP-PO.js"></script>', "")
html = html.replace('<link rel="stylesheet" crossorigin href="/assets/index-Ut9xlv71.css">', f"<style>\n{css}\n</style>")

# Put the JS at the end of the body so the #root div exists first
html = html.replace("</body>", f'<script type="module">\n{js.replace("</script", "<\\/script")}\n</script>\n</body>')

open("valence-single.html", "w", encoding="utf-8").write(html)

