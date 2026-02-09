async function processClaim() {
  const fileInput = document.getElementById("fileInput");
  const loading = document.getElementById("loading");
  const result = document.getElementById("result");

  if (!fileInput.files.length) {
    alert("Please select a PDF or TXT file");
    return;
  }

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  loading.classList.remove("hidden");
  result.classList.add("hidden");

  try {
    const response = await fetch("/process-claim", {
      method: "POST",
      body: formData
    });

    const data = await response.json();

    document.getElementById("route").innerText = data.recommendedRoute;
    document.getElementById("reason").innerText = data.reasoning;

    const missingList = document.getElementById("missingFields");
    missingList.innerHTML = "";
    data.missingFields.forEach(field => {
      const li = document.createElement("li");
      li.innerText = field;
      missingList.appendChild(li);
    });

    document.getElementById("extractedFields").innerText =
      JSON.stringify(data.extractedFields, null, 2);

    result.classList.remove("hidden");

  } catch (error) {
    alert("Error processing claim");
  } finally {
    loading.classList.add("hidden");
  }
}
