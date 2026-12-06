import base64, glob, pathlib, io
from estilos_foto import *
from playwright.sync_api import sync_playwright
from PIL import Image
thumbs=[]
for f in sorted(glob.glob('' + str(pathlib.Path(__file__).resolve().parent.parent / 'posts') + '/m-*_01.jpg'))[:9]:
    im=Image.open(f);im.thumbnail((300,375));b=io.BytesIO();im.save(b,'JPEG',quality=80);thumbs.append(base64.b64encode(b.getvalue()).decode())
S=[("poster-1",poster("colheitadeira-dourada","5 *pilares* que todo RTV precisa dominar","Arraste para o lado →","Carreira no agro")),
   ("poster-2",poster("trator-por-do-sol","vender no agro é _pouco._ é preciso *entender* o campo.",tag="Enter Harvest",tam=104)),
   ("grade-1",grade(1,"chega sem *preparo*","Visita sem saber nada da fazenda vira conversa perdida.","produtor-chapeu")),
   ("grade-2",grade(2,"fala _demais_","Quem apresenta tudo não escuta o que o produtor precisa.","dois-produtores-silo",fundo="amarelo")),
   ("cinema-1",cinema("pulverizadores-aereo","Do campo à contratação:","talento comercial","A Enter Harvest seleciona, forma e conecta profissionais às empresas do agro.",["Seleção","Formação","Avaliação","Conexão"])),
   ("perfil-1",perfil(thumbs))]
out=pathlib.Path('amostra_foto');out.mkdir(exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={"width":1080,"height":1350})
    for n,h in S:
        pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{CSS}</style></head><body>{h}</body></html>");pg.wait_for_timeout(200)
        pg.screenshot(path=str(out/f"{n}.png"))
    br.close()
fs=sorted(out.glob('*.png'));W,H=360,450
s=Image.new('RGB',(3*W,2*H),'white')
for i,f in enumerate(fs):s.paste(Image.open(f).resize((W,H)),((i%3)*W,(i//3)*H))
s.save('amostra_foto_sheet.png')
