const dropzone = document.getElementById("dropzone");
const fileInput = document.createElement("input");
fileInput.type = "file";
fileInput.multiple = true;
fileInput.accept = "application/pdf";

const statusList = document.getElementById("statusList");
const outputSection = document.getElementById("outputSection");
const jsonOutput = document.getElementById("jsonOutput");
const downloadBtn = document.getElementById("downloadBtn");

document.getElementById("selectFiles").addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", async (e) => await handleFiles(Array.from(e.target.files)));

dropzone.addEventListener("dragover", e => {
  e.preventDefault();
  dropzone.style.background = "rgba(255,255,255,0.15)";
});

dropzone.addEventListener("dragleave", e => dropzone.style.background = "rgba(255,255,255,0.05)");

dropzone.addEventListener("drop", async e => {
  e.preventDefault();
  dropzone.style.background = "rgba(255,255,255,0.05)";
  await handleFiles(Array.from(e.dataTransfer.files));
});

async function handleFiles(files) {
  let combinedJSON = {};
  for (const file of files) {
    const li = document.createElement("li");
    li.textContent = `${file.name} — Uploading...`;
    statusList.appendChild(li);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/upload", {
        method: "POST",
        body: formData
      });
      if (!res.ok) throw new Error("Upload failed");

      const fileJSON = await res.json();
      combinedJSON[file.name] = fileJSON;

      li.textContent = `${file.name} — Processed ✅`;
      li.classList.add("success");
    } catch (err) {
      li.textContent = `${file.name} — Error ❌`;
      li.classList.add("error");
    }
  }

  // Display combined JSON
  jsonOutput.value = JSON.stringify(combinedJSON, null, 2);
  outputSection.classList.remove("hidden");
}

// Download button
downloadBtn.addEventListener("click", () => {
  const blob = new Blob([jsonOutput.value], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "ctd_extraction.json";
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
});
