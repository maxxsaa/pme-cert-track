/**
 * Web app Apps Script : appelée par la page hop après un clic.
 * Déploie : Deploy > New deployment > Web app
 *   Execute as: Me
 *   Who has access: Anyone
 * Colle l’URL dans track/index.html (BRIDGE_URL).
 */
function doGet(e) {
  return handle_(e);
}

function doPost(e) {
  return handle_(e);
}

function handle_(e) {
  var p = (e && e.parameter) || {};
  var id = p.id || p.lead_id || "vide";
  var societe = p.societe || "";
  var etape = p.etape || "";
  var certificat = p.certificat || "";
  var persona = p.persona || "";
  var subject = "PMECERT-CLIC " + id + (societe ? " " + societe : "");
  var body = [
    "Signal de clic pour le registre PME Cert.",
    "lead_id=" + id,
    "societe=" + societe,
    "etape=" + etape,
    "certificat=" + certificat,
    "persona=" + persona,
  ].join("\n");
  MailApp.sendEmail({
    to: Session.getActiveUser().getEmail() || "max.salomon@ulb.be",
    subject: subject,
    body: body,
  });
  return ContentService
    .createTextOutput(JSON.stringify({ ok: true, subject: subject }))
    .setMimeType(ContentService.MimeType.JSON);
}
