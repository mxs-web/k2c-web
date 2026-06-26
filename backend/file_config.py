UPLOAD_CATEGORIES = [
    "Requirement", "Work Done", "CAD File", "Gerber File", "Schematic", "PCB Design",
    "Site Plan", "Drawing", "BOM", "Report", "Image Reference", "Archive",
    "Invoice", "Payment Proof", "Presentation", "Manufacturing Notes", "Inspection Data"
]

ALLOWED_EXTENSIONS = {
    "cad": [".step", ".stp", ".stl", ".iges", ".igs", ".dwg", ".dxf", ".sldprt", ".sldasm", ".slddrw", ".f3d", ".ipt", ".iam", ".prt", ".asm", ".obj", ".3mf"],
    "gerber_pcb": [".gbr", ".ger", ".gtl", ".gbl", ".gts", ".gbs", ".gto", ".gbo", ".gko", ".gm1", ".drl", ".xln", ".kicad_pcb", ".kicad_sch", ".sch", ".brd", ".pcb", ".dsn", ".cam", ".ipc", ".net", ".bom"],
    "site_plan": [".pdf", ".dwg", ".dxf", ".rvt", ".ifc", ".skp", ".pln", ".layout"],
    "documents": [".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".txt", ".md", ".rtf"],
    "images": [".png", ".jpg", ".jpeg", ".webp", ".svg", ".tif", ".tiff"],
    "archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "data": [".json", ".xml", ".yaml", ".yml", ".log"]
}

ALL_EXTENSIONS = sorted({ext for group in ALLOWED_EXTENSIONS.values() for ext in group})
