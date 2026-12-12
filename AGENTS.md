# Website rules
- Keep the product hub in index.html with semantic design tokens in hub.css; leave legacy supporting-page styles in style.css to avoid unrelated layout changes.
- Feature only verified available products; do not present sleeping Streamlit apps or pilots as live services.
- Keep card previews labelled as illustrative samples, not user testimonials or actual output screenshots.
- Preserve existing contact, policy and public documentation URLs; keep their availability statements aligned with the homepage.
- Keep the legacy service-worker.js as a retiring worker so returning visitors shed stale cache-first HTML; retain manifest metadata without adding offline behavior.
- Run tests/test-hub.py against a local HTTP server before publishing homepage changes.
