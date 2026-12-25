import io,sys
from PIL import Image,ImageOps,ImageCms,ImageFilter
import numpy as np
Image.MAX_IMAGE_PIXELS=None
im=ImageOps.exif_transpose(Image.open('photo.jpg'));icc=im.info.get('icc_profile');im=im.convert('RGB')
if icc: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'))
W,H=im.size;s=H/1920;x0=int(W*.668)-int(H*9/16)//2
def cut(a,b):return im.crop((round(x0+a*s),0,round(x0+b*s),H)).resize((b-a,1920),3)
w=np.array(cut(-300,1380));print(W,(x0+1380*s))
rk=np.array(cut(0,1080));m=np.array(Image.open('/tmp/su/rock.png').split()[3])
Image.fromarray(rk).save('rk.png');rk.tofile('rock.raw');m2=np.array(Image.fromarray(m).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(.8)));m2.tofile('mask.raw')
np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(5))).tofile('maskb.raw')
# plain sea behind the rock, taken from the water beside it
d=np.array(Image.fromarray((m>8).astype('uint8')*255).filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(6))).astype('float32')[...,None]/255
o=w[:,300:1380].astype('float32');src=w[:,900:1680].astype('float32')
sh=np.concatenate([src,src[:,::-1][:,:300]],1)
w[:,300:1380]=(o*(1-d)+sh*d).astype('uint8');w.tofile('sea.raw');Image.fromarray(w).save('sea.png')
