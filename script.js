document.addEventListener("DOMContentLoaded", function() {
  const toggles = document.querySelectorAll(".toggle-switch");
  const turnAllOffSwitch = document.getElementById("turn-all-off-switch");
  const turnAllOnSwitch = document.getElementById("turn-all-on-switch");

  function updateLedStatus() {
    fetch("/led_status")
      .then(response => response.json())
      .then(data => {
        for (const [ledName, state] of Object.entries(data)) {
          const ledElement = document.getElementById(ledName + "-status");
          const toggleSwitch = document.querySelector(`.toggle-switch[data-led='${ledName}']`);
          if (ledElement) {
            ledElement.innerHTML =
              `${ledName.charAt(0).toUpperCase() + ledName.slice(1)} està actualment: <strong>${state ? "ON" : "OFF"}</strong>`;
          }
          if (toggleSwitch) {
            toggleSwitch.checked = state;
          }
        }
        updateMasterSwitches(); // Actualizar los switches principales
      })
      .catch(error => console.error("Error fetching LED status:", error));
  }

  function toggleLed(ledName, state) {
    fetch("/toggle", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ led_name: ledName, state: state })
    })
    .then(response => response.json())
    .then(data => {
      if (data.status === "OK") {
        document.getElementById(`${ledName}-status`).innerHTML =
          `${ledName.charAt(0).toUpperCase() + ledName.slice(1)} està actualment: <strong>${state ? "ON" : "OFF"}</strong>`;
      } else {
        console.error("Error updating LED:", data.message);
      }
      updateMasterSwitches();
    })
    .catch(error => console.error("Fetch error:", error));
  }

  function updateMasterSwitches() {
    const states = Array.from(toggles).map(toggle => toggle.checked);
    turnAllOffSwitch.checked = states.every(state => state === false);
    turnAllOnSwitch.checked = states.every(state => state === true);
  }

  toggles.forEach(toggle => {
    toggle.addEventListener("change", function() {
      toggleLed(this.getAttribute("data-led"), this.checked);
    });
  });

  if (turnAllOffSwitch) {
    turnAllOffSwitch.addEventListener("change", function() {
      if (this.checked) {
        toggles.forEach(toggle => {
          toggle.checked = false;
          toggleLed(toggle.getAttribute("data-led"), false);
        });
      }
    });
  }

  if (turnAllOnSwitch) {
    turnAllOnSwitch.addEventListener("change", function() {
      if (this.checked) {
        fetch("/toggle_all_on", { method: "POST", headers: { "Content-Type": "application/json" } })
          .then(response => response.json())
          .then(data => {
            if (data.status === "OK") {
              toggles.forEach(toggle => {
                toggle.checked = true;
                const ledName = toggle.getAttribute("data-led");
                document.getElementById(`${ledName}-status`).innerHTML =
                  `${ledName.charAt(0).toUpperCase() + ledName.slice(1)} està actualment: <strong>ON</strong>`;
              });
            }
          })
          .catch(error => console.error("Fetch error:", error));
      }
    });
  }

  setInterval(updateLedStatus, 1000);
});
