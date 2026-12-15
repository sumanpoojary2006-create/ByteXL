const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");

const html = fs.readFileSync(__dirname + "/../index.html", "utf8");
const source = html.slice(html.indexOf("  function canvasToBlob("), html.indexOf("  async function uploadImage("));
const calls = [];
const canvas = {
  width: 0, height: 0,
  getContext() { return { drawImage() { calls.push("draw"); } }; },
  toBlob(resolve, type) { calls.push(type); resolve(new Blob(["PNG"], {type})); },
};
const context = {
  Blob, document: { createElement: () => canvas },
  URL: {createObjectURL: () => "blob:test", revokeObjectURL: () => calls.push("revoke")},
  Image: class {naturalWidth=440;naturalHeight=224;set src(value) {this.onload();}},
  extName: () => ".svg", baseName: () => "reach.svg",
  mimeTypes: {".svg":"image/svg+xml"},
};
vm.createContext(context);
vm.runInContext("const IMAGE_OPTIMIZE_MAX_DIMENSION=1920,IMAGE_OPTIMIZE_MIN_BYTES=10000;" + source, context);

(async () => {
  const result = await context.optimizeImageForUpload("reach.svg", new TextEncoder().encode("<svg/>"));
  assert.equal(result.filename, "reach.png");
  assert.equal(result.blob.type, "image/png");
  assert.equal(canvas.width, 880);
  assert.equal(canvas.height, 448);
  assert.deepEqual(calls, ["draw", "image/png", "revoke"]);
  console.log("SVGs rasterize to a transparent 2x PNG before upload.");
})().catch(error => { console.error(error); process.exitCode = 1; });
