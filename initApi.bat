:: Create and activate environment
python -m venv venv
:: Windows: venv\Scripts\activate
source venv/bin/activate  

:: Install core dependencies
python -m pip install fastapi uvicorn openai sqlalchemy psycopg2-binary python-dotenv

:: Create the file
echo "fastapi\nuvicorn\nopenai\nsqlalchemy\npsycopg2-binary" > requirements.txt

:: Install everything
python -m pip install -r requirements.txt