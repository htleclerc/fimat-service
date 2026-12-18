// Modèles Word du papier à en-tête FIMAT SERVICE (import-export), versions claire et sombre.
// Usage : node build_word.js <dossier_des_images_en_tete> <dossier_de_sortie>
// Les images d'en-tête (header-clair.png, header-sombre.png) sont des captures de l'en-tête HTML (build_entete.py),
// 794 px de large à l'échelle 3 ; elles sont posées derrière le texte, en pleine largeur, dans l'en-tête Word.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Header, Footer, Table, TableRow, TableCell,
  WidthType, BorderStyle, AlignmentType, HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom,
  TextWrappingType,
} = require("docx");

const [imgDir, outDir] = process.argv.slice(2);
const FONT = "Montserrat";
const INK = "111111";
const RULE = "C9D6EA";
const A4W = 11906; // DXA
const MARGIN_LR = 1134; // 2 cm
const CONTENT = A4W - 2 * MARGIN_LR;

const t = (text, o = {}) => new TextRun({ text, font: FONT, color: INK, size: 21, ...o });
const label = (text) => new Paragraph({ spacing: { after: 40 }, children: [t(text.toUpperCase(), { bold: true, size: 15, characterSpacing: 40 })] });
const line = (text, o = {}) => new Paragraph({ spacing: { after: 20 }, children: [t(text, o)] });
const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const noBorders = { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none };

function build(mode, headerPx) {
  const png = fs.readFileSync(path.join(imgDir, `header-${mode}.png`));
  const hMm = headerPx / 96 * 25.4;                 // hauteur de l'en-tête en mm
  const topDxa = Math.round((hMm + 14) / 25.4 * 1440); // texte du courrier 14 mm sous l'en-tête

  const header = new Header({
    children: [new Paragraph({
      children: [new ImageRun({
        type: "png", data: png,
        transformation: { width: 794, height: headerPx },
        altText: { title: "En-tête FIMAT SERVICE", description: "Logo FIMAT Service et coordonnées", name: "entete" },
        floating: {
          horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: 0 },
          verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: 0 },
          wrap: { type: TextWrappingType.NONE }, behindDocument: true, allowOverlap: true,
        },
      })],
    })],
  });

  const small = { size: 15, color: "333333" };
  const footer = new Footer({
    children: [
      new Paragraph({ border: { top: { style: BorderStyle.SINGLE, size: 4, color: RULE, space: 6 } }, alignment: AlignmentType.CENTER, spacing: { after: 20 },
        children: [t("FIMAT SERVICE", { ...small, bold: true, color: INK }), t(" · SAS au capital de 2 000 € · 60 rue François 1er, 75008 Paris · RCS Paris 134 022 243", small)] }),
      new Paragraph({ alignment: AlignmentType.CENTER,
        children: [t("SIRET [numéro] · TVA intracommunautaire [numéro] · EORI [numéro]", small)] }),
    ],
  });

  const half = Math.floor(CONTENT / 2);
  const cell = (children, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: noBorders, children,
    margins: { top: 0, bottom: 0, left: 0, right: 0 } });
  const blocks = new Table({
    width: { size: CONTENT, type: WidthType.DXA }, columnWidths: [half, CONTENT - half], borders: noBorders,
    rows: [new TableRow({ children: [
      cell([label("Références"), line("Réf. : [référence]"), line("Dossier : [n° de dossier]")], half),
      cell([label("Destinataire"), line("[Société]", { bold: true }), line("[Nom du contact]"), line("[Adresse]"), line("[Code postal, ville, pays]")], CONTENT - half),
    ] })],
  });

  const body = [
    blocks,
    new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { before: 360, after: 360 }, children: [t("Paris, le [date]")] }),
    new Paragraph({ spacing: { after: 280 }, children: [t("Objet : ", { bold: true }), t("[objet du courrier]")] }),
    new Paragraph({ spacing: { after: 200 }, children: [t("Madame, Monsieur,")] }),
    new Paragraph({ spacing: { after: 200, line: 300 }, alignment: AlignmentType.JUSTIFIED, children: [t("[Texte du courrier]")] }),
    new Paragraph({ spacing: { after: 200, line: 300 }, alignment: AlignmentType.JUSTIFIED,
      children: [t("Nous vous prions d'agréer, Madame, Monsieur, l'expression de nos salutations distinguées.")] }),
    new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { before: 480, after: 20 }, children: [t("[Prénom Nom]", { bold: true })] }),
    new Paragraph({ alignment: AlignmentType.RIGHT, children: [t("[Fonction], FIMAT SERVICE")] }),
  ];

  const doc = new Document({
    creator: "FIMAT SERVICE", title: "Papier à en-tête FIMAT SERVICE",
    styles: { default: { document: { run: { font: FONT, size: 21, color: INK } } } },
    sections: [{
      properties: { page: { size: { width: A4W, height: 16838 },
        margin: { top: topDxa, bottom: 1500, left: MARGIN_LR, right: MARGIN_LR, header: 0, footer: 560 } } },
      headers: { default: header }, footers: { default: footer }, children: body,
    }],
  });
  return Packer.toBuffer(doc).then((buf) => {
    const out = path.join(outDir, `FIMAT_modele-courrier_${mode}.docx`);
    fs.writeFileSync(out, buf); console.log("écrit", out);
  });
}

Promise.all([build("clair", 150), build("sombre", 176)]);
