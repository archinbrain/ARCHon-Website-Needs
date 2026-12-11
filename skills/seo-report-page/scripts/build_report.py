"""Create a new standalone static report; never deploy or overwrite a folder."""
import argparse,datetime,json,shutil
from pathlib import Path
from validate_report import validate
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);g=p.add_mutually_exclusive_group();g.add_argument('--data',type=Path);g.add_argument('--demo',action='store_true');p.add_argument('--name');a=p.parse_args()
 assets=Path(__file__).resolve().parents[1]/'assets/report';source=a.data or assets/('demo.synthetic.json' if a.demo else 'blank.json');d=validate(json.loads(source.read_bytes()))
 if a.name:d['site']['name']=a.name
 d['updatedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat();out=a.out.resolve();assert not out.exists(),'Existing output refused; choose a new preview directory'
 out.mkdir(parents=True)
 for n in ('index.html','report.css','report.js'):shutil.copyfile(assets/n,out/n)
 (out/'report.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8',newline='\n');print(str(out))
if __name__=='__main__':main()
