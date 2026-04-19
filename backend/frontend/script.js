function scrollToAnalyzer() {
  document.getElementById("analyzer").scrollIntoView({
    behavior: "smooth",
  });
}

function toggleDarkMode() {
  document.body.classList.toggle("dark");
}

function resetAnalyzer() {
  document.getElementById("resumeText").value = "";
  document.getElementById("jobDescription").value = "";
  document.getElementById("resultSection").innerHTML = "";
}

async function analyzeResume() {
  let text = document.getElementById("resumeText").value;

  let jobDescription = document.getElementById("jobDescription").value;

  let file = document.getElementById("fileUpload").files[0];

  document.getElementById("loading").style.display = "block";

  let response;

  if (file) {
    let formData = new FormData();

    formData.append("file", file);

    formData.append("job_description", jobDescription);

    response = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",
      body: formData,
    });
  } else {
    response = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        resume: text,
        job_description: jobDescription,
      }),
    });
  }

  let data = await response.json();

  document.getElementById("loading").style.display = "none";

  displayResults(data);
}

function displayResults(data) {
  let html = `<div class="result-card">

<h3>Top Job Predictions</h3>

<canvas id="predictionChart"></canvas>

<h3>Skills</h3>
`;

  data.skills.forEach((skill) => {
    html += `<span class="skill">${skill}</span>`;
  });

  html += `

<h3>Resume Score</h3>

<div class="score-meter">
<div class="score-fill" style="width:${data.score}%"></div>
</div>

${data.score}/100

<h3>Suggestions</h3>
`;

  data.suggestions.forEach((s) => {
    html += `<p>• ${s}</p>`;
  });

  html += `<h3>Career Paths</h3>`;

  data.career_paths.forEach((c) => {
    html += `<p>${c}</p>`;
  });

  if (data.job_match) {
    html += `

<h3>ATS Job Match</h3>

<p><b>Match Score:</b> ${data.job_match.match_score}%</p>

<h4>Matched Keywords</h4>
`;

    data.job_match.matched_keywords.forEach((k) => {
      html += `<span class="skill">${k}</span>`;
    });

    html += `<h4>Missing Keywords</h4>`;

    data.job_match.missing_keywords.forEach((k) => {
      html += `<span class="skill">${k}</span>`;
    });
  }

  html += `</div>`;

  document.getElementById("resultSection").innerHTML = html;

  drawChart(data.predictions);
}

function drawChart(predictions) {
  let labels = [];
  let values = [];

  predictions.forEach((p) => {
    labels.push(p.role);
    values.push(p.score);
  });

  const ctx = document.getElementById("predictionChart");

  new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Prediction Confidence",
          data: values,
        },
      ],
    },
  });
}
