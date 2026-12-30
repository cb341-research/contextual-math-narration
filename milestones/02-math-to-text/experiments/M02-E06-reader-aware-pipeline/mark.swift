// AI author: Codex (OpenAI). PDFKit rectangle annotations, source coordinates in points.
import Foundation
import PDFKit
import AppKit

struct Locator: Decodable {
    let page: Int
    let page_height_pt: Double
    let bbox_pt: [Double]
}
struct Block: Decodable {
    let id: String
    let locator: Locator
}
struct Packets: Decodable {
    let blocks: [Block]
}

let arguments = CommandLine.arguments
guard arguments.count == 4 else {
    fputs("Usage: mark.swift packets.json source.pdf selected.pdf\n", stderr)
    exit(2)
}
let packets = try JSONDecoder().decode(Packets.self, from: Data(contentsOf: URL(fileURLWithPath: arguments[1])))
guard let doc = PDFDocument(url: URL(fileURLWithPath: arguments[2])) else { exit(1) }
for block in packets.blocks {
    let locator = block.locator
    guard let page = doc.page(at: locator.page - 1), locator.bbox_pt.count == 4 else { exit(1) }
    let b = locator.bbox_pt
    let padding = 2.0
    let bounds = CGRect(
        x: b[0] - padding,
        y: locator.page_height_pt - b[3] - padding,
        width: b[2] - b[0] + 2 * padding,
        height: b[3] - b[1] + 2 * padding
    )
    let annotation = PDFAnnotation(bounds: bounds, forType: .square, withProperties: nil)
    annotation.color = .black
    let border = PDFBorder()
    border.lineWidth = 0.85
    annotation.border = border
    annotation.interiorColor = NSColor(calibratedWhite: 0.8, alpha: 0.12)
    annotation.userName = "Codex (OpenAI)"
    annotation.contents = "🤖 AI formula selection " + block.id + " — Codex (OpenAI)"
    page.addAnnotation(annotation)
}
guard doc.write(to: URL(fileURLWithPath: arguments[3])) else { exit(1) }
guard let marked = PDFDocument(url: URL(fileURLWithPath: arguments[3])) else { exit(1) }
let annotations = (0..<marked.pageCount).flatMap { marked.page(at: $0)?.annotations ?? [] }
guard annotations.filter({ $0.userName == "Codex (OpenAI)" }).count == packets.blocks.count else { exit(1) }
print("Verified \(packets.blocks.count) persisted PDFKit annotations.")
