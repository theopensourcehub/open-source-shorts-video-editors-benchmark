import json,sys,subprocess
URL='http://127.0.0.1:4731/mcp'; TOK='drifttesttoken'
def rpc(method,params=None,id=1):
    body=json.dumps({"jsonrpc":"2.0","id":id,"method":method,"params":params or {}})
    r=subprocess.run(['docker','exec','-i','drift-bench','curl','-s','-m','3000','-X','POST',URL,'-H','Authorization: Bearer '+TOK,'-H','Content-Type: application/json','-H','Accept: application/json, text/event-stream','--data-binary','@-'],input=body,capture_output=True,text=True).stdout
    if 'data:' in r[:12]:
        r=[l[5:] for l in r.split('\n') if l.startswith('data:')][-1]
    return json.loads(r)
def call(name,args=None):
    d=rpc('tools/call',{"name":name,"arguments":args or {}})
    res=d.get('result',d)
    try: return json.loads(res['content'][0]['text'])
    except Exception: return res
if __name__=='__main__':
    n=sys.argv[1]; a=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
    print(json.dumps(call(n,a),ensure_ascii=False)[:int(sys.argv[3]) if len(sys.argv)>3 else 3000])
