function drawPredictionChart(predictions) {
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
