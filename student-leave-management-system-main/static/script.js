function selectRole(role) {
  document.getElementById("selectedRole").innerText = "Selected Role: " + role;

  // Update active button styling
  if (event && event.target) {
    document.querySelectorAll(".role-buttons button").forEach((btn) => {
      btn.classList.remove("active");
    });
    event.target.classList.add("active");
  }

  document.getElementById("role").value = role;

  const dynamicFields = document.getElementById("dynamicFields");

  // STUDENT LOGIN
  if (role === "Student") {
    dynamicFields.innerHTML = `

      <div class="input-box">
        <input type="text"
        name="student_name"
        placeholder="Student Name"
        required>
      </div>

      <div class="input-box">
        <input type="text"
        name="roll_number"
        placeholder="Roll Number (e.g., CSE001)"
        required>
      </div>

      <div class="input-box">
        <select name="department" id="student_department" required onchange="updateSections()">
          <option value="">Select Department</option>
          <option value="CSE">Computer Science Engineering</option>
          <option value="IT">Information Technology</option>
          <option value="EEE">Electrical and Electronics Engineering</option>
          <option value="ECE">Electronics and Communication Engineering</option>
          <option value="MECH">Mechanical Engineering</option>
          <option value="EI">Electronics & Instrumentation</option>
          <option value="CYBER">Cyber Security</option>
          <option value="AUTO">Automobile Engineering</option>
        </select>
      </div>

      <div class="input-box">
        <select name="section" id="student_section" required>
          <option value="">Select Section</option>
          <option value="A">Section A</option>
          <option value="B">Section B</option>
          <option value="C">Section C</option>
          <option value="D">Section D</option>
        </select>
      </div>

      <div class="input-box">
        <input type="password"
        name="password"
        placeholder="Password (pass123)"
        required>
      </div>

    `;
  }

  // FACULTY LOGIN
  else if (role === "Faculty") {
    dynamicFields.innerHTML = `

      <div class="input-box">
        <input type="text"
        name="faculty_name"
        placeholder="Faculty Name"
        required>
      </div>

      <div class="input-box">
        <input type="text"
        name="faculty_id"
        placeholder="Faculty ID (e.g., FAC_CSE_A)"
        required>
      </div>

      <div class="input-box">
        <select name="department" id="faculty_department" required>
          <option value="">Select Department</option>
          <option value="CSE">Computer Science Engineering</option>
          <option value="IT">Information Technology</option>
          <option value="EEE">Electrical and Electronics Engineering</option>
          <option value="ECE">Electronics and Communication Engineering</option>
          <option value="MECH">Mechanical Engineering</option>
          <option value="EI">Electronics & Instrumentation</option>
          <option value="CYBER">Cyber Security</option>
          <option value="AUTO">Automobile Engineering</option>
        </select>
      </div>

      <div class="input-box">
        <select name="section" id="faculty_section" required>
          <option value="">Select Section</option>
          <option value="A">Section A</option>
          <option value="B">Section B</option>
          <option value="C">Section C</option>
          <option value="D">Section D</option>
        </select>
      </div>

      <div class="input-box">
        <input type="password"
        name="password"
        placeholder="Password (fac123)"
        required>
      </div>

    `;
  }

  // HOD LOGIN
  else if (role === "HOD") {
    dynamicFields.innerHTML = `

      <div class="input-box">
        <input type="text"
        name="hod_name"
        placeholder="HOD Name"
        required>
      </div>

      <div class="input-box">
        <input type="text"
        name="hod_id"
        placeholder="HOD ID (e.g., HOD_CSE)"
        required>
      </div>

      <div class="input-box">
        <select name="department" id="hod_department" required>
          <option value="">Select Department</option>
          <option value="CSE">Computer Science Engineering</option>
          <option value="IT">Information Technology</option>
          <option value="EEE">Electrical and Electronics Engineering</option>
          <option value="ECE">Electronics and Communication Engineering</option>
          <option value="MECH">Mechanical Engineering</option>
          <option value="EI">Electronics & Instrumentation</option>
          <option value="CYBER">Cyber Security</option>
          <option value="AUTO">Automobile Engineering</option>
        </select>
      </div>

      <div class="input-box">
        <input type="password"
        name="password"
        placeholder="Password (hod123)"
        required>
      </div>

    `;
  }

  // WARDEN LOGIN
  else if (role === "Warden") {
    dynamicFields.innerHTML = `

      <div class="input-box">
        <input type="text"
        name="warden_name"
        placeholder="Warden Name"
        required>
      </div>

      <div class="input-box">
        <input type="password"
        name="password"
        placeholder="Password (warden123)"
        required>
      </div>

    `;
  } else if (role === "Admin") {
    dynamicFields.innerHTML = `

      <div class="input-box">
        <input type="text"
        name="admin_name"
        placeholder="Admin Name"
        required>
      </div>

      <div class="input-box">
        <input type="password"
        name="password"
        placeholder="Password (admin123)"
        required>
      </div>

    `;
  }
}

function showForm(formId) {
  document.querySelectorAll(".form-section").forEach((form) => {
    form.style.display = "none";
  });

  document.getElementById(formId).style.display = "block";

  // Scroll to form
  document.getElementById(formId).scrollIntoView({ behavior: "smooth" });
}

function hideForm() {
  document.querySelectorAll(".form-section").forEach((form) => {
    form.style.display = "none";
  });
}

function updateSections() {
  // This function can be used to dynamically update sections if needed
  // Currently, all departments have sections A, B, C, D
}

// Handle rejection with form submission
function rejectRequest(requestId, requestType, dashboardType) {
  if (confirm("Are you sure you want to reject this request?")) {
    const form = document.createElement("form");
    form.method = "POST";
    form.action = `/${dashboardType}-reject/${requestId}/${requestType}`;
    document.body.appendChild(form);
    form.submit();
  }
}

// Faculty and HOD Fallback Data
const facultyData = {
  'CSE': {
    'A': { id: 'FAC_CSE_A', name: 'Prof. Sharma' },
    'B': { id: 'FAC_CSE_B', name: 'Prof. Patel' },
    'C': { id: 'FAC_CSE_C', name: 'Prof. Gupta' },
    'D': { id: 'FAC_CSE_D', name: 'Prof. Desai' }
  },
  'IT': {
    'A': { id: 'FAC_IT_A', name: 'Prof. Kumar' },
    'B': { id: 'FAC_IT_B', name: 'Prof. Singh' },
    'C': { id: 'FAC_IT_C', name: 'Prof. Verma' },
    'D': { id: 'FAC_IT_D', name: 'Prof. Nair' }
  },
  'EEE': {
    'A': { id: 'FAC_EEE_A', name: 'Prof. Raj' },
    'B': { id: 'FAC_EEE_B', name: 'Prof. Jain' },
    'C': { id: 'FAC_EEE_C', name: 'Prof. Malhotra' },
    'D': { id: 'FAC_EEE_D', name: 'Prof. Reddy' }
  },
  'ECE': {
    'A': { id: 'FAC_ECE_A', name: 'Prof. Khan' },
    'B': { id: 'FAC_ECE_B', name: 'Prof. Kapoor' },
    'C': { id: 'FAC_ECE_C', name: 'Prof. Saxena' },
    'D': { id: 'FAC_ECE_D', name: 'Prof. Arora' }
  },
  'MECH': {
    'A': { id: 'FAC_MECH_A', name: 'Prof. Sinha' },
    'B': { id: 'FAC_MECH_B', name: 'Prof. Bhat' },
    'C': { id: 'FAC_MECH_C', name: 'Prof. Menon' },
    'D': { id: 'FAC_MECH_D', name: 'Prof. Iyer' }
  },
  'EI': {
    'A': { id: 'FAC_EI_A', name: 'Prof. Misra' },
    'B': { id: 'FAC_EI_B', name: 'Prof. Nambiar' },
    'C': { id: 'FAC_EI_C', name: 'Prof. Chopra' },
    'D': { id: 'FAC_EI_D', name: 'Prof. Dutta' }
  },
  'CYBER': {
    'A': { id: 'FAC_CYBER_A', name: 'Prof. Roy' },
    'B': { id: 'FAC_CYBER_B', name: 'Prof. Sharma' },
    'C': { id: 'FAC_CYBER_C', name: 'Prof. Pillai' },
    'D': { id: 'FAC_CYBER_D', name: 'Prof. Ghosh' }
  },
  'AUTO': {
    'A': { id: 'FAC_AUTO_A', name: 'Prof. Mehta' },
    'B': { id: 'FAC_AUTO_B', name: 'Prof. Bose' },
    'C': { id: 'FAC_AUTO_C', name: 'Prof. Das' },
    'D': { id: 'FAC_AUTO_D', name: 'Prof. Rao' }
  }
};

const hodData = {
  'CSE': { id: 'HOD_CSE', name: 'Dr. Ramesh Kumar' },
  'IT': { id: 'HOD_IT', name: 'Dr. Priya Sharma' },
  'EEE': { id: 'HOD_EEE', name: 'Dr. Ajay Verma' },
  'ECE': { id: 'HOD_ECE', name: 'Dr. Vikram Singh' },
  'MECH': { id: 'HOD_MECH', name: 'Dr. Suresh Kumar' },
  'EI': { id: 'HOD_EI', name: 'Dr. Kavya Singh' },
  'CYBER': { id: 'HOD_CYBER', name: 'Dr. Neha Gupta' },
  'AUTO': { id: 'HOD_AUTO', name: 'Dr. Rajesh Patel' }
};

// Global Function to Update Faculty and HOD Select options dynamically
function updateFacultyAndHOD(formEl) {
  if (!formEl) return;
  const deptSelect = formEl.querySelector('[name="department"]');
  const secSelect = formEl.querySelector('[name="section"]');
  const facSelect = formEl.querySelector('[name="faculty_id"]');
  const hodSelect = formEl.querySelector('[name="hod_id"]');

  if (!deptSelect || !secSelect || !facSelect || !hodSelect) return;

  const dept = deptSelect.value;
  const sec = secSelect.value;

  // Clear previous options but keep placeholder
  facSelect.innerHTML = '<option value="">Select Faculty Advisor</option>';
  hodSelect.innerHTML = '<option value="">Select HOD</option>';

  if (dept && sec) {
    // Attempt fetch from backend
    fetch(`/api/get-faculty/${dept}/${sec}`)
      .then(r => r.json())
      .then(data => {
        if (data && data.faculty_id) {
          facSelect.innerHTML = `<option value="${data.faculty_id}" selected>${data.faculty_name} (${data.faculty_id})</option>`;
        } else {
          // static fallback
          if (facultyData[dept] && facultyData[dept][sec]) {
            const f = facultyData[dept][sec];
            facSelect.innerHTML = `<option value="${f.id}" selected>${f.name} (${f.id})</option>`;
          } else {
            facSelect.innerHTML = `<option value="FAC_${dept}_${sec}" selected>Faculty Advisor (${dept} - ${sec})</option>`;
          }
        }
      })
      .catch(() => {
        // fallback
        if (facultyData[dept] && facultyData[dept][sec]) {
          const f = facultyData[dept][sec];
          facSelect.innerHTML = `<option value="${f.id}" selected>${f.name} (${f.id})</option>`;
        } else {
          facSelect.innerHTML = `<option value="FAC_${dept}_${sec}" selected>Faculty Advisor (${dept} - ${sec})</option>`;
        }
      });
  }

  if (dept) {
    fetch(`/api/get-hod/${dept}`)
      .then(r => r.json())
      .then(data => {
        if (data && data.hod_id) {
          hodSelect.innerHTML = `<option value="${data.hod_id}" selected>${data.hod_name} (${data.hod_id})</option>`;
        } else {
          if (hodData[dept]) {
            const h = hodData[dept];
            hodSelect.innerHTML = `<option value="${h.id}" selected>${h.name} (${h.id})</option>`;
          } else {
            hodSelect.innerHTML = `<option value="HOD_${dept}" selected>HOD (${dept})</option>`;
          }
        }
      })
      .catch(() => {
        if (hodData[dept]) {
          const h = hodData[dept];
          hodSelect.innerHTML = `<option value="${h.id}" selected>${h.name} (${h.id})</option>`;
        } else {
          hodSelect.innerHTML = `<option value="HOD_${dept}" selected>HOD (${dept})</option>`;
        }
      });
  }
}

// Add auto listeners
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form").forEach(form => {
    const deptSelect = form.querySelector('[name="department"]');
    const secSelect = form.querySelector('[name="section"]');
    if (deptSelect && secSelect) {
      const handler = () => updateFacultyAndHOD(form);
      deptSelect.addEventListener("change", handler);
      secSelect.addEventListener("change", handler);
      
      // Initial trigger if values are preset
      if (deptSelect.value || secSelect.value) {
        handler();
      }
    }
  });
});

