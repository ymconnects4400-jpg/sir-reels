// mouth <picture>... : prints "file x y w h" of the mouth and chin in pixels from the top left, or "file none"
import AppKit
import Vision
let files = Array(CommandLine.arguments.dropFirst()); var out = [String](repeating: "", count: files.count); let lock = NSLock()
DispatchQueue.concurrentPerform(iterations: files.count) { i in autoreleasepool {
  var line = "\(files[i]) none"
  if let d = NSImage(contentsOfFile: files[i]), let c = d.cgImage(forProposedRect: nil, context: nil, hints: nil) {
    let r = VNDetectFaceLandmarksRequest(); try? VNImageRequestHandler(cgImage: c).perform([r]); let S = CGSize(width: c.width, height: c.height)
    if let f = r.results?.max(by: { $0.boundingBox.width < $1.boundingBox.width }), let m = f.landmarks?.outerLips?.pointsInImage(imageSize: S), !m.isEmpty {
      let xs = m.map(\.x), ys = m.map(\.y), low = min(ys.min()!, f.boundingBox.minY * S.height)
      line = "\(files[i]) \(Int(xs.min()!)) \(Int(S.height - ys.max()!)) \(Int(xs.max()! - xs.min()!)) \(Int(ys.max()! - low))" } }
  lock.lock(); out[i] = line; lock.unlock() } }
print(out.joined(separator: "\n"))
