import os,sys,time,hmac,hashlib,json
from pathlib import Path
from urllib.parse import urlencode
os.environ.update(BOT_TOKEN="1:abc",ADMIN_ID="1",WEBHOOK_URL="https://x/webhook",WEBHOOK_SECRET="s",DATABASE_URL="x",ADMIN_API_TOKEN="t",SHOP_FRONTEND_URL="https://f.example/a")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import db
db.init_db=lambda:None
db.get_product=lambda i:{"name":"Pen","price":100} if i==1 else None
db.create_order=lambda *a:7
from fastapi.testclient import TestClient
from app.main import app
def sign(age=0,token="1:abc"):
    d={"auth_date":str(int(time.time())-age),"user":json.dumps({"id":5,"first_name":"a"})}
    k=hmac.new(b"WebAppData",token.encode(),hashlib.sha256).digest()
    d["hash"]=hmac.new(k,"\n".join(f"{x}={d[x]}" for x in sorted(d)).encode(),hashlib.sha256).hexdigest()
    return urlencode(d)
c=TestClient(app)
def o(i,pid=1): return c.post("/orders/",json=dict(init_data=i,customer_name="a",address="b",postal_code="1",phone_number="12345",items=[{"id":pid,"quantity":3}],total_price=1))


def test_server_sets_price():
    r = o(sign())
    assert r.status_code == 200 and r.json()["total_price"] == 300


def test_bad_requests_rejected():
    assert [o(i).status_code for i in ("junk", sign(token="2:zz"), sign(90000))] == [401] * 3
    assert o(sign(), 9).status_code == 400
    assert c.post("/webhook", json={}).status_code == 401
