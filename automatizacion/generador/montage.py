import sys, glob
from PIL import Image
def mont(paths, out, cols=4, w=420):
    ims=[Image.open(p).convert('RGB') for p in paths]
    ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
    rows=(len(ims)+cols-1)//cols
    h=max(i.height for i in ims)
    sheet=Image.new('RGB',(cols*w+(cols+1)*10, rows*h+(rows+1)*10),(120,120,120))
    for k,i in enumerate(ims):
        sheet.paste(i,(10+(k%cols)*(w+10),10+(k//cols)*(h+10)))
    sheet.save(out)
if __name__=='__main__':
    out=sys.argv[1]; cols=int(sys.argv[2]); w=int(sys.argv[3]); mont(sys.argv[4:],out,cols,w)
