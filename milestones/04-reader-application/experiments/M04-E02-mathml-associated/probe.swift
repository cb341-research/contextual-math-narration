// AI author: Codex (OpenAI). PDFKit text and CoreGraphics object-level probe.
import Foundation
import PDFKit
import CoreGraphics

func require(_ condition: Bool, _ message: String) {
    if !condition {
        FileHandle.standardError.write(Data((message + "\n").utf8))
        exit(1)
    }
}

func dictionary(_ parent: CGPDFDictionaryRef, _ key: String) -> CGPDFDictionaryRef {
    var result: CGPDFDictionaryRef?
    require(CGPDFDictionaryGetDictionary(parent, key, &result), "Missing dictionary: \(key)")
    return result!
}

func array(_ parent: CGPDFDictionaryRef, _ key: String) -> CGPDFArrayRef {
    var result: CGPDFArrayRef?
    require(CGPDFDictionaryGetArray(parent, key, &result), "Missing array: \(key)")
    return result!
}

func item(_ parent: CGPDFArrayRef, _ index: Int) -> CGPDFDictionaryRef {
    var result: CGPDFDictionaryRef?
    require(CGPDFArrayGetDictionary(parent, index, &result), "Missing dictionary at index \(index)")
    return result!
}

func name(_ parent: CGPDFDictionaryRef, _ key: String) -> String {
    var result: UnsafePointer<CChar>?
    require(CGPDFDictionaryGetName(parent, key, &result), "Missing name: \(key)")
    return String(cString: result!)
}

func string(_ parent: CGPDFDictionaryRef, _ key: String) -> String? {
    var result: CGPDFStringRef?
    guard CGPDFDictionaryGetString(parent, key, &result), let result,
          let value = CGPDFStringCopyTextString(result) else { return nil }
    return value as String
}

func streamData(_ parent: CGPDFDictionaryRef, _ key: String) -> Data {
    var result: CGPDFStreamRef?
    require(CGPDFDictionaryGetStream(parent, key, &result), "Missing stream: \(key)")
    let stream = result!
    let properties = CGPDFStreamGetDictionary(stream)!
    require(name(properties, "Subtype") == "application/mathml+xml", "Incorrect MIME type")
    var format = CGPDFDataFormat.raw
    let bytes = CGPDFStreamCopyData(stream, &format)!
    return bytes as Data
}

let here = URL(fileURLWithPath: #filePath).deletingLastPathComponent()
let e06 = here.deletingLastPathComponent().deletingLastPathComponent().deletingLastPathComponent()
    .appendingPathComponent("02-math-to-text/experiments/M02-E06-reader-aware-pipeline/source.pdf")
let baseline = PDFDocument(url: e06)!
let originalText = baseline.page(at: 0)!.string!
let expectedAlt = [
    "Equation one. Mu equals the sum of two, four and six, divided by three, which equals four.",
    "Equation two. Delta equals six minus mu, which equals two."
]
print("PDFKit and CoreGraphics, macOS \(ProcessInfo.processInfo.operatingSystemVersionString)")
for filename in ["mathml-associated.pdf", "mathml-with-alt.pdf"] {
    let doc = PDFDocument(url: here.appendingPathComponent(filename))!
    require(doc.pageCount == 1 && doc.page(at: 0)?.string == originalText, "PDFKit text differs")
    let core = doc.documentRef!
    let tree = dictionary(core.catalog!, "StructTreeRoot")
    let structure = item(array(tree, "K"), 0)
    let children = array(structure, "K")
    var formulaCount = 0
    for index in 0..<CGPDFArrayGetCount(children) {
        let formula = item(children, index)
        guard name(formula, "S") == "Formula" else { continue }
        let attachments = array(formula, "AF")
        require(CGPDFArrayGetCount(attachments) == 1, "Unexpected number of associated files")
        let spec = item(attachments, 0)
        require(name(spec, "AFRelationship") == "Supplement", "Incorrect association")
        let xmlFile = "equation-\(formulaCount + 1).mml"
        require(string(spec, "F") == xmlFile, "Incorrect filename")
        let embedded = dictionary(spec, "EF")
        let expected = try Data(contentsOf: here.appendingPathComponent(xmlFile))
        require(streamData(embedded, "F") == expected, "Association bytes differ")
        require(string(formula, "Alt") == (filename == "mathml-with-alt.pdf" ? expectedAlt[formulaCount] : nil),
                "Incorrect Alt")
        formulaCount += 1
    }
    require(formulaCount == 2, "Formula count differs")
    print("\(filename): PDFKit page.string retained; CoreGraphics traverses 2 Formula /AF associations and exact MathML.")
}
