// cutout <in> <out.png>: keeps real transparency; otherwise removes the background. Trims empty edges, max 1200 px.
import AppKit
import CoreImage
import Vision
let a = CommandLine.arguments, ctx = CIContext(), space = CGColorSpace(name: CGColorSpace.sRGB)!
guard a.count > 2, let src = CIImage(contentsOf: URL(fileURLWithPath: a[1]), options: [.applyOrientationProperty: true]) else { print("cannot read picture"); exit(1) }
func pixels(_ c: CGImage) -> [UInt8] { var d = [UInt8](repeating: 0, count: c.width * c.height * 4); d.withUnsafeMutableBytes { let x = CGContext(data: $0.baseAddress, width: c.width, height: c.height, bitsPerComponent: 8, bytesPerRow: c.width * 4, space: space, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!; x.draw(c, in: CGRect(x: 0, y: 0, width: c.width, height: c.height)) }; return d }
var im = src, how = "kept its transparent background"
let c0 = ctx.createCGImage(src, from: src.extent)!, p0 = pixels(c0), w0 = c0.width, h0 = c0.height
let corners = [0, w0 - 1, (h0 - 1) * w0, h0 * w0 - 1].filter { p0[$0 * 4 + 3] < 20 }.count
if corners < 3 {
  let h = VNImageRequestHandler(ciImage: src), r = VNGenerateForegroundInstanceMaskRequest(); try? h.perform([r])
  guard let o = r.results?.first, let b = try? o.generateMaskedImage(ofInstances: o.allInstances, from: h, croppedToInstancesExtent: false) else { print("no clear object found: ask for a plain white background and one object"); exit(2) }
  im = CIImage(cvPixelBuffer: b); how = "background removed"
}
let c1 = ctx.createCGImage(im, from: im.extent)!, p = pixels(c1), w = c1.width, h = c1.height
var x0 = w, x1 = 0, y0 = h, y1 = 0
for y in 0..<h { for x in 0..<w where p[(y * w + x) * 4 + 3] > 12 { x0 = min(x0, x); x1 = max(x1, x); y0 = min(y0, y); y1 = max(y1, y) } }
guard x1 > x0, y1 > y0 else { print("picture is empty"); exit(2) }
let cut = CIImage(cgImage: c1.cropping(to: CGRect(x: x0, y: y0, width: x1 - x0 + 1, height: y1 - y0 + 1))!), k = min(1, 1200 / max(cut.extent.width, cut.extent.height))
let fin = cut.transformed(by: CGAffineTransform(scaleX: k, y: k))
try! ctx.writePNGRepresentation(of: fin, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: space)
print("saved \(a[2]) \(Int(fin.extent.width))x\(Int(fin.extent.height)), \(how)")
