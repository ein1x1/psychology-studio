import AppKit
let dir=ProcessInfo.processInfo.environment["SERIF_DIR"]!+"/"
func color(_ r:CGFloat,_ g:CGFloat,_ b:CGFloat)->NSColor{NSColor(srgbRed:r/255,green:g/255,blue:b/255,alpha:1)}
for e in [true,false] {
let k=e ? "xface":"bface"
let bitmap=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1920,pixelsHigh:1080,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let gc=NSGraphicsContext(bitmapImageRep:bitmap)!
NSGraphicsContext.current=gc
let c=gc.cgContext
c.interpolationQuality = .high
func rect(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat)->CGRect{CGRect(x:x,y:1080-y-h,width:w,height:h)}
func pic(_ name:String,_ r:CGRect){let img=NSImage(contentsOfFile:"batch/"+name)!;c.draw(img.cgImage(forProposedRect:nil,context:nil,hints:nil)!,in:r)}
NSGradient(starting:color(15,82,151),ending:color(1,12,26))!.draw(fromCenter:NSPoint(x:1350,y:630),radius:0,toCenter:NSPoint(x:1350,y:630),radius:1200,options:.drawsAfterEndingLocation)
let a:[[CGFloat]]=e ? [[113,270],[123,230,131,228,141,205],[145,181,149,177,166,165],[166,160,153,142,160,143],[165,143,171,157,178,160],[175,150,163,123,169,121],[175,119,180,143,189,149],[186,134,176,109,182,112],[190,111,193,139,202,143],[203,139,193,115,201,115],[208,115,205,128,215,138],[212,131,207,106,208,98],[204,76,191,62,211,53],[228,34,264,34,275,52],[286,62,287,85,288,94],[294,85,295,105,297,112],[297,120,292,126,288,126],[288,132,288,139,300,145],[340,161,355,139,381,203],[405,227,411,244,425,270]] : [[76,270],[89,247,104,250,117,215],[128,211,130,225,144,187],[155,162,191,167,220,137],[206,138,205,116,203,107],[204,100,206,106,209,107],[205,84,185,60,204,51],[224,30,250,29,268,46],[279,58,282,73,284,90],[293,80,301,120,289,119],[286,134,294,143,319,148],[319,134,293,111,298,91],[295,82,302,84,306,92],[307,87,309,86,312,86],[312,72,308,51,319,52],[319,57,321,78,325,90],[356,96,338,112,358,139],[383,193,400,185,423,241],[425,253,418,265,414,270]]
let z:CGFloat=e ? 5.35:5.1
func pt(_ x:CGFloat,_ y:CGFloat)->CGPoint{CGPoint(x:(e ? 1420:1270)+(x-(e ? 250:244))*z,y:1080-67-(y-34)*z)}
let p=CGMutablePath();p.move(to:pt(a[0][0],270))
for v in a.dropFirst(){p.addCurve(to:pt(v[4],v[5]),control1:pt(v[0],v[1]),control2:pt(v[2],v[3]))};p.closeSubpath()
c.saveGState();c.addPath(p);c.clip();c.addPath(p.copy(strokingWithWidth:7,lineCap:.round,lineJoin:.round,miterLimit:2));c.addPath(p);c.clip(using:.evenOdd);pic(k+".png",CGRect(origin:pt(0,270),size:CGSize(width:480*z,height:270*z)));c.restoreGState()
if e {
 for i in 0...2 {pic("book21.png",rect(334+CGFloat(i)*9,635-CGFloat(i)*72,543,543))}
} else {
 for i in 0...2 {c.saveGState();c.setStrokeColor(color(57,137,213).cgColor);c.setLineWidth(3);c.strokeEllipse(in:rect(354,758+CGFloat(i)*30,625,156));c.restoreGState()}
 pic("brain45.png",rect(448,620,440,440))
}
func label(_ s:String,_ y:CGFloat,_ size:CGFloat,_ col:NSColor){
 let f=CGFont(CGDataProvider(url:URL(fileURLWithPath:dir+"SourceHanSerifCN-Heavy.otf") as CFURL)!)!
 let font=CTFontCreateWithGraphicsFont(f,size,nil,nil)
 let line=CTLineCreateWithAttributedString(NSAttributedString(string:s,attributes:[.font:font,.foregroundColor:col]))
 c.saveGState();c.setShadow(offset:CGSize(width:4,height:-10),blur:12,color:NSColor.black.cgColor);c.textPosition=CGPoint(x:(e ? 635:642)-CTLineGetTypographicBounds(line,nil,nil,nil)/2,y:1080-y);CTLineDraw(line,c);c.restoreGState()
}
label(e ? "学习目标":"认识自己",283,e ? 167:168,.white)
label(e ? "怎么定":"看这三点",538,e ? 218:168,color(255,210,89))
try bitmap.representation(using:.jpeg,properties:[.compressionFactor:0.96])!.write(to:URL(fileURLWithPath:"batch/out/"+(e ? "学习目标":"认识自己")+"_封面.jpg"))
}
