// Détourage par Vision (macOS 14+) : swift detourer.swift entree.jpg sortie.png [indices d'instances, ex. 1,2]
import Vision
import CoreImage
import Foundation
let a = CommandLine.arguments
let img = CIImage(contentsOf: URL(fileURLWithPath: a[1]), options: [.applyOrientationProperty: true])!
let h = VNImageRequestHandler(ciImage: img)
let r = VNGenerateForegroundInstanceMaskRequest()
try h.perform([r])
guard let o = r.results?.first else { print("aucun sujet", a[1]); exit(1) }
print(a[1].suffix(18), "sujets :", o.allInstances.map { $0 })
let choix = a.count > 3 ? IndexSet(a[3].split(separator: ",").map { Int($0)! }) : o.allInstances
let b = try o.generateMaskedImage(ofInstances: choix, from: h, croppedToInstancesExtent: false)
try CIContext().writePNGRepresentation(of: CIImage(cvPixelBuffer: b), to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
