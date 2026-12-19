# Contributing to University Chatbot | MUST

Thanks for wanting to help. Keep the prospectus truthful, the typing smooth, and the commits weird.

## How to contribute

1. Fork the repo and create a branch from `main`.
2. Make your change. Keep it small and focused.
3. Run the checks:

   ```bash
   python -m pytest tests/ -q
   ```

   or

   ```bash
   python -m unittest tests.test_app tests.test_chatbot -v
   ```

4. Commit with a conventional prefix (`feat:`, `docs:`, `fix:`, `chore:`). Extra points for poetic phrasing.
5. Open a pull request against `main`.

## Style

- Backend: Python, Flask, deterministic intent scoring in `think.py`.
- Frontend: vanilla JS in `static/chat.js`; no build step.
- Styling: inline CSS in `templates/index.html`.
- Do not commit secrets, keys, or real credentials.

## Conduct

Be respectful. This is a student information tool; cite MUST officially where claims are made about fees, intakes, or programmes.
