To activate python virtual env, use command:
.venv\Scripts\activate
or
.\venv\Scripts\Activate.ps1

Install package:
py -m pip install python-dotenv

Install packages declare in README.md
pip install -r requirements.txt

Run test 
python -m pytest tests/test_get_clothes.py -s
-s to show the print

Dev mcp:
 mcp dev mcp_server.py 

Working on:
- Making the getting clothing set more reusable and testable, like more comprehensive get clothes when the style is casual or not casual instead of just if else
