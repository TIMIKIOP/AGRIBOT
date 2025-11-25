// ===== Agribot Frontend Logic =====
document.addEventListener('DOMContentLoaded', function(){
  const user = localStorage.getItem('agribot_user') || 'Guest';
  const welcome = document.getElementById('welcome');
  if (welcome) welcome.textContent = 'Hello, ' + user;

  // Logout
  document.getElementById('logout')?.addEventListener('click', function(){
    localStorage.removeItem('agribot_user');
    window.location.href = 'index.html';
  });

  // ✅ Sidebar Navigation (active section switch)
  const sidebarItems = document.querySelectorAll('.sidebar nav li');
  const allViews = document.querySelectorAll('.view');

  function showView(viewName) {
    allViews.forEach(v => v.classList.remove('active'));
    const target = document.getElementById('view-' + viewName);
    if (target) target.classList.add('active');
    window.scrollTo({ top: 0, behavior: 'smooth' });

    // Auto-fetch data when opening sections
    if (viewName === "news") fetchNews("India");
  }

  showView('home');

  sidebarItems.forEach(li => {
    li.addEventListener('click', () => {
      sidebarItems.forEach(x => x.classList.remove('active'));
      li.classList.add('active');
      const view = li.getAttribute('data-view');
      showView(view);
    });
  });

 // === 🌾 Crop Recommendation (Backend connected) ===
const cropSubmit = document.getElementById("cropSubmit");
const cropRes = document.getElementById("cropRes");

cropSubmit?.addEventListener("click", async () => {
  const N = document.getElementById("n").value;
  const P = document.getElementById("p").value;
  const K = document.getElementById("k").value;
  const pH = document.getElementById("ph").value;

  if (!N || !P || !K || !pH) {
    alert("Please fill all values!");
    return;
  }

  cropRes.innerHTML = "🌾 Analyzing soil composition...";

  try {
    const res = await fetch("http://127.0.0.1:5003/recommend_crop", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ N, P, K, pH }),
    });

    const data = await res.json();
    if (data.status === "success") {
      cropRes.innerHTML = `
        <div style="
          border-radius:12px;
          padding:15px;
          background:#e0ffe0;
          border:2px solid #00c853;
          box-shadow:0 0 10px #00c853;
          display:inline-block;
        ">
          <b>🌾 Recommended Crop:</b> ${data.recommended_crop}<br>
          <b>📊 Confidence:</b> ${(data.confidence * 100).toFixed(2)}%
        </div>
      `;
    } else {
      cropRes.innerHTML = `<span style="color:red;">⚠️ ${data.message}</span>`;
    }
  } catch (err) {
    cropRes.innerHTML = "<span style='color:red;'>❌ Error connecting to Crop API (port 5003)</span>";
    console.error(err);
  }
});


  // === 🧪 Labs Locator ===
document.getElementById('labSearch')?.addEventListener('click', async ()=>{
  const city = document.getElementById('labCity').value.trim() || "Delhi";
  const labRes = document.getElementById('labRes');
  labRes.innerHTML = "🔍 Searching labs in " + city + "...";

  try {
    const res = await fetch(`http://127.0.0.1:5002/get_labs?city=${city}`);
    const data = await res.json();
    if (data.status === "success" && data.labs?.length) {
      labRes.innerHTML = `
        <h3>🧪 Labs near ${data.city}</h3>
        <p>📍 Coordinates: ${data.latitude.toFixed(4)}, ${data.longitude.toFixed(4)}</p>
        <ul style="list-style:none;padding:0;">
          ${data.labs.map(lab => `
            <li style="margin-bottom:10px;">
              <strong>${lab.name}</strong><br>
              <a href="${lab.maps_link}" target="_blank">📍 Open in Google Maps</a>
            </li>
          `).join('')}
        </ul>
      `;
    } else {
      labRes.innerHTML = "⚠️ No labs found for this city.";
    }
  } catch (err) {
    labRes.innerHTML = "❌ Error: Could not connect to Labs API.";
  }
});

  // === ☁️ Weather Analysis ===
  document.getElementById('weatherBtn')?.addEventListener('click', async () => {
  const city = document.getElementById('weatherCity').value.trim();
  const out = document.getElementById('weatherRes');

  if (!city) {
    out.innerHTML = '<p style="color:orange;">⚠️ Please enter a city name first!</p>';
    return;
  }

  out.innerHTML = '<p>Fetching live weather data... 🌤️</p>';

  try {
    const res = await fetch(`http://127.0.0.1:5004/get_weather?city=${encodeURIComponent(city)}`);
    const data = await res.json();

    if (data.status === "success") {
      out.innerHTML = `
        <div class="glass-card" style="padding:15px;margin-top:10px;text-align:left;">
          <h3>🌍 ${data.city}, ${data.country}</h3>
          <p><b>🌡️ Temperature:</b> ${data.temperature}°C</p>
          <p><b>💧 Humidity:</b> ${data.humidity}%</p>
          <p><b>🌥️ Condition:</b> ${data.condition}</p>
        </div>
      `;
    } else {
      out.innerHTML = `<p style="color:red;">⚠️ ${data.message}</p>`;
    }
  } catch (err) {
    out.innerHTML = "<p style='color:red;'>❌ Error connecting to backend (port 5004).</p>";
  }
});

 // ===== Fetch Live News from Flask API =====
async function fetchNews(city = "India") {
  const newsList = document.getElementById("newsList");
  newsList.innerHTML = "<li>Loading latest agriculture news...</li>";

  try {
    const response = await fetch(`http://127.0.0.1:5000/get_news?city=${city}`);
    const data = await response.json();

    if (data.status === "success") {
      newsList.innerHTML = "";
      data.articles.forEach(item => {
        const li = document.createElement("li");
        li.innerHTML = `
          <strong>${item.title}</strong><br>
          <small>${item.source || "Unknown Source"}</small><br>
          <p>${item.description || ""}</p>
          <a href="${item.link}" target="_blank" class="btn small primary">Read More</a>
        `;
        newsList.appendChild(li);
      });
    } else {
      newsList.innerHTML = `<li>⚠️ Unable to fetch news: ${data.message}</li>`;
    }
  } catch (err) {
    newsList.innerHTML = "<li>❌ Error connecting to backend. Make sure Flask is running.</li>";
  }
}

  // === 🌿 Disease Detection ===
  const dfile = document.getElementById("dfile");
  const dsubmit = document.getElementById("dsubmit");
  const dresult = document.getElementById("dresult");

  dsubmit?.addEventListener("click", async () => {
    if (!dfile.files[0]) {
      alert("Please upload an image of the leaf!");
      return;
    }

    const fd = new FormData();
    fd.append("file", dfile.files[0]);
    dresult.innerHTML = "🧠 Analyzing leaf using AI models...";

    try {
      const res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        body: fd,
      });
      const data = await res.json();

      if (data.error) {
        dresult.innerHTML = "❌ " + data.error;
        return;
      }

      let color = "#ffffff";
      if (data.disease?.toLowerCase().includes("healthy")) color = "#00c853";
      else if (data.disease?.toLowerCase().includes("spot")) color = "#ffb300";
      else color = "#d50000";

      dresult.innerHTML = `
        <div style="
          border-radius:12px;
          padding:15px;
          background:${color}22;
          border:2px solid ${color};
          box-shadow:0 0 12px ${color};
          display:inline-block;
        ">
          <b style="color:${color};">🧠 Model Used:</b> ${data.model_used}<br>
          <b style="color:${color};">Disease:</b> ${data.disease}<br>
          <b style="color:${color};">Confidence:</b> ${(data.confidence * 100).toFixed(2)}%<br>
          <b>Suggestion:</b> ${data.suggestion}
        </div>
      `;
    } catch (err) {
      dresult.innerHTML = "⚠️ Error connecting to Disease API.";
    }
  });
});


// ==== DASHBOARD DYNAMIC DATA ====

// You can later fetch this from backend or DB
const farmerData = {
  name: "Utkarsh Thori",
  age: 21,
  location: "Sirsa, Haryana",
  email: "utkarsh@example.com",
  contact: "+91 9876543210",
  acres: "12.5 acres",
  crops: "Wheat, Rice, Cotton",
  irrigation: "Drip + Canal",
  loan: "2,50,000",
  loanStatus: "Active",
  income: "4,80,000",
  health: 85,
  weather: { city: "Chennai", temp: "28°C", condition: "Clear Sky" }
};

// Auto-fill the dashboard values
window.addEventListener("DOMContentLoaded", () => {
  document.getElementById("farmerName").innerText = farmerData.name;
  document.getElementById("farmerAge").innerText = farmerData.age;
  document.getElementById("farmerLocation").innerText = farmerData.location;
  document.getElementById("farmerEmail").innerText = farmerData.email;
  document.getElementById("farmerContact").innerText = farmerData.contact;
  document.getElementById("farmAcres").innerText = farmerData.acres;
  document.getElementById("farmCrops").innerText = farmerData.crops;
  document.getElementById("farmIrrigation").innerText = farmerData.irrigation;
  document.getElementById("loanAmount").innerText = farmerData.loan;
  document.getElementById("loanStatus").innerText = farmerData.loanStatus;
  document.getElementById("annualIncome").innerText = farmerData.income;
  document.getElementById("healthBar").style.width = farmerData.health + "%";
  document.getElementById("dashWeatherCity").innerText = farmerData.weather.city;
  document.getElementById("dashWeatherTemp").innerText = farmerData.weather.temp;
  document.getElementById("dashWeatherCondition").innerText = farmerData.weather.condition;
});


// ===== 🌍 Multi-Language Support =====

// Text translations (you can add more easily)
const translations = {
  en: {
    dashboard: "Dashboard",
    disease: "Disease Detection",
    crop: "Crop Recommendation",
    labs: "Labs Locator",
    weather: "Weather Analysis",
    news: "News & Tips",
    welcome: "Welcome to Agribot",
    subtitle: "A beautiful dashboard for smart agriculture operations.",
    submit: "Submit",
  },
  hi: {
    dashboard: "डैशबोर्ड",
    disease: "फसल रोग पहचान",
    crop: "फसल सिफारिश",
    labs: "प्रयोगशाला लोकेटर",
    weather: "मौसम विश्लेषण",
    news: "समाचार और सुझाव",
    welcome: "एग्रीबॉट में आपका स्वागत है",
    subtitle: "स्मार्ट कृषि संचालन के लिए एक सुंदर डैशबोर्ड।",
    submit: "जमा करें",
  },
  ta: {
    dashboard: "டாஷ்போர்டு",
    disease: "நோய் கண்டறிதல்",
    crop: "பயிர் பரிந்துரை",
    labs: "ஆய்வகங்கள் கண்டறிதல்",
    weather: "வானிலை பகுப்பாய்வு",
    news: "செய்திகளும் குறிப்புகளும்",
    welcome: "அக்ரிபாட்‌க்கு வரவேற்கிறோம்",
    subtitle: "நுண்ணறிவு வேளாண்மைக்கான அழகான டாஷ்போர்டு.",
    submit: "சமர்ப்பிக்கவும்",
  },
  pa: {
    dashboard: "ਡੈਸ਼ਬੋਰਡ",
    disease: "ਬਿਮਾਰੀ ਪਛਾਣ",
    crop: "ਫਸਲ ਸਿਫਾਰਸ਼",
    labs: "ਲੈਬ ਖੋਜਕਾਰ",
    weather: "ਮੌਸਮ ਵਿਸ਼ਲੇਸ਼ਣ",
    news: "ਖਬਰਾਂ ਅਤੇ ਸੁਝਾਅ",
    welcome: "ਐਗ੍ਰੀਬਾਟ ਵਿਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ",
    subtitle: "ਸਮਾਰਟ ਖੇਤੀ ਲਈ ਇੱਕ ਸੁੰਦਰ ਡੈਸ਼ਬੋਰਡ।",
    submit: "ਜਮ੍ਹਾਂ ਕਰੋ",
  },
};

// Apply selected language
function changeLanguage(lang) {
  const t = translations[lang] || translations["en"];

  // Sidebar
  document.querySelector('li[data-view="home"]').textContent = t.dashboard;
  document.querySelector('li[data-view="disease"]').textContent = t.disease;
  document.querySelector('li[data-view="crop"]').textContent = t.crop;
  document.querySelector('li[data-view="labs"]').textContent = t.labs;
  document.querySelector('li[data-view="weather"]').textContent = t.weather;
  document.querySelector('li[data-view="news"]').textContent = t.news;

  // Headings
  document.querySelector("#view-home h1").textContent = t.welcome;
  document.querySelector("#view-home p.muted").textContent = t.subtitle;

  // Buttons
  document.querySelectorAll("button").forEach((btn) => {
    if (btn.textContent.trim().toLowerCase() === "submit") {
      btn.textContent = t.submit;
    }
  });
}

// Event listener
document.getElementById("langSelect")?.addEventListener("change", (e) => {
  const lang = e.target.value;
  localStorage.setItem("agribot_lang", lang);
  changeLanguage(lang);
});

// Load saved language on startup
window.addEventListener("DOMContentLoaded", () => {
  const savedLang = localStorage.getItem("agribot_lang") || "en";
  document.getElementById("langSelect").value = savedLang;
  changeLanguage(savedLang);
});
