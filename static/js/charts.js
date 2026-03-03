const rows = document.querySelectorAll("tbody tr");

const labels = [];
const packages = [];
const placed = [];

rows.forEach(row => {
  labels.push(row.children[0].innerText);

  // ✅ FIX: remove 'LPA' and parse float
  const pkgText = row.children[3].innerText.replace("LPA", "").trim();
  packages.push(parseFloat(pkgText));

  placed.push(parseInt(row.children[6].innerText));
});

// 📊 BAR CHART – PACKAGE OFFERED
new Chart(document.getElementById("barChart"), {
  type: "bar",
  data: {
    labels: labels,
    datasets: [{
      label: "Package (LPA)",
      data: packages,
      backgroundColor: "#0f766e",
      borderRadius: 10,
      barThickness: 50
    }]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    animation: {
      duration: 1200,
      easing: "easeOutQuart"
    },
    scales: {
      y: {
        beginAtZero: true,
        suggestedMax: Math.max(...packages) + 1,
        ticks: {
          stepSize: 1,
          callback: value => value + " LPA"
        }
      }
    },
    plugins: {
      legend: {
        display: true
      }
    }
  }
});

// 🥧 DOUGHNUT CHART – STUDENTS PLACED
new Chart(document.getElementById("pieChart"), {
  type: "doughnut",
  data: {
    labels: labels,
    datasets: [{
      data: placed,
      backgroundColor: ["#14b8a6", "#0f766e", "#5eead4"]
    }]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    animation: {
      animateRotate: true,
      duration: 1200
    },
    plugins: {
      legend: {
        position: "bottom"
      }
    }
  }
});
