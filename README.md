To activate python virtual env, use command:
.venv\Scripts\activate
or
.\venv\Scripts\Activate.ps1

Install packages
pip install -r requirements.txt

Run test 
python -m pytest tests/test_get_clothes.py -s
-s to show the print

### Dev mcp:
mcp dev mcp_server.py 

### Docker:
docker build -t clothing-assistant:local .
docker run --rm -it --env-file .env clothing-assistant:local
