net start MySQL
mysql -u root -p

python -m venv .venv
.\.venv\Scripts\activate

pip install -r requirements.txt

flask db migrate -m "Add customer_name to Transaction"
flask db upgrade
flask db migrate -m "Initial migration"
flask db upgrade
flask db init
set FLASK_APP=APP
flask run --host=127.0.0.1
flask db migrate -m "Add user_id to Transaction"
flask db upgrade
python seed_products.py
git add .
git commit -m "Initial commit of my system"
git push -u origin main
git add requirements.txt Procfile
git commit -m "Add requirements and Procfile for deployment"
git push origin main
python -m pip install flask-dance