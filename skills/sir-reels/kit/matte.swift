import Vision
import CoreImage
import AppKit
let a = CommandLine.arguments, ctx = CIContext()
let files = Array(a.dropFirst(2))
DispatchQueue.concurrentPerform(iterations: files.count) { i in autoreleasepool {
  let u = URL(fileURLWithPath: files[i]); guard let im = CIImage(contentsOf: u) else { return }
  let r = VNGeneratePersonSegmentationRequest(); r.qualityLevel = .accurate; r.outputPixelFormat = kCVPixelFormatType_OneComponent8
  try? VNImageRequestHandler(ciImage: im).perform([r]); guard let b = r.results?.first?.pixelBuffer else { return }
  var m = CIImage(cvPixelBuffer: b); m = m.transformed(by: CGAffineTransform(scaleX: im.extent.width / m.extent.width, y: im.extent.height / m.extent.height))
  let o = im.applyingFilter("CIBlendWithMask", parameters: ["inputBackgroundImage": CIImage(color: .clear).cropped(to: im.extent), "inputMaskImage": m])
  try? ctx.writePNGRepresentation(of: o, to: URL(fileURLWithPath: a[1] + "/" + u.deletingPathExtension().lastPathComponent + ".png"), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
} }
