// Main Application Logic

let currentPage = 1;
let currentPatientPage = 1;
let currentDoctorPage = 1;
let currentStaffPage = 1;
let allDepartments = [];
let allPatients = [];
let allDoctors = [];

// Initialize application
document.addEventListener('DOMContentLoaded', () => {
    showDashboard();
    loadDepartments();
});

// Navigation
function showSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('.section').forEach(section => {
        section.classList.add('d-none');
    });
    // Show selected section
    document.getElementById(sectionId).classList.remove('d-none');
}

function showDashboard() {
    showSection('dashboardSection');
    loadDashboardStats();
    loadUpcomingAppointments();
    loadAvailableDoctors();
}

function showPatients() {
    showSection('patientsSection');
    currentPatientPage = 1;
    loadPatients(1);
}

function showDoctors() {
    showSection('doctorsSection');
    currentDoctorPage = 1;
    loadDoctors(1);
}

function showAppointments() {
    showSection('appointmentsSection');
    loadAppointments();
}

function showDepartments() {
    showSection('departmentsSection');
    loadDepartmentsCards();
}

function showStaff() {
    showSection('staffSection');
    currentStaffPage = 1;
    loadStaff(1);
}

// Dashboard Functions
async function loadDashboardStats() {
    try {
        const stats = await getStatistics();
        if (stats) {
            document.getElementById('stat-patients').textContent = stats.total_patients || 0;
            document.getElementById('stat-doctors').textContent = stats.total_doctors || 0;
            document.getElementById('stat-appointments').textContent = stats.total_appointments || 0;
            document.getElementById('stat-scheduled').textContent = stats.scheduled_appointments || 0;
        }
    } catch (error) {
        console.error('Error loading statistics:', error);
    }
}

async function loadUpcomingAppointments() {
    try {
        const data = await getUpcomingAppointments();
        const container = document.getElementById('upcomingApts');
        
        if (data.appointments && data.appointments.length > 0) {
            let html = '';
            data.appointments.slice(0, 5).forEach(apt => {
                const date = new Date(apt.appointment_date);
                html += `
                    <div class="mb-3 pb-2 border-bottom">
                        <strong>${apt.patient_name}</strong> with <strong>${apt.doctor_name}</strong>
                        <br>
                        <small class="text-muted">
                            <i class="fas fa-calendar-alt"></i> ${date.toLocaleDateString()} ${date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}
                        </small>
                    </div>
                `;
            });
            container.innerHTML = html;
        } else {
            container.innerHTML = '<p class="text-muted">No upcoming appointments</p>';
        }
    } catch (error) {
        console.error('Error loading appointments:', error);
    }
}

async function loadAvailableDoctors() {
    try {
        const data = await getAvailableDoctors();
        const container = document.getElementById('availableDocs');
        
        if (data.doctors && data.doctors.length > 0) {
            let html = '';
            data.doctors.slice(0, 5).forEach(doc => {
                html += `
                    <div class="mb-3 pb-2 border-bottom">
                        <strong>${doc.name}</strong>
                        <br>
                        <small class="text-muted">
                            <i class="fas fa-stethoscope"></i> ${doc.specialization} | ${doc.department_name}
                        </small>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (error) {
        console.error('Error loading doctors:', error);
    }
}

// Patient Functions
async function loadPatients(page = 1) {
    try {
        const data = await getAllPatients(page, 10);
        const tbody = document.getElementById('patientsList');
        
        if (data.patients && data.patients.length > 0) {
            let html = '';
            data.patients.forEach(patient => {
                const badge = patient.is_active ? 
                    '<span class="badge badge-active">Active</span>' : 
                    '<span class="badge badge-inactive">Inactive</span>';
                    
                html += `
                    <tr>
                        <td>${patient.id}</td>
                        <td><strong>${patient.name}</strong></td>
                        <td>${patient.email || '-'}</td>
                        <td>${patient.phone}</td>
                        <td>${patient.blood_group || '-'}</td>
                        <td>${badge}</td>
                        <td>
                            <div class="action-buttons">
                                <button class="btn btn-sm btn-info" onclick="editPatient(${patient.id})">
                                    <i class="fas fa-edit"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="confirmDeletePatient(${patient.id})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                `;
            });
            tbody.innerHTML = html;
            
            // Setup pagination
            setupPagination('patientPagination', data.pages, page, (newPage) => loadPatients(newPage));
        } else {
            tbody.innerHTML = '<tr><td colspan="7" class="text-center">No patients found</td></tr>';
        }
    } catch (error) {
        console.error('Error loading patients:', error);
    }
}

async function searchPatients() {
    const query = document.getElementById('patientSearch').value;
    if (query.length < 2) {
        loadPatients(1);
        return;
    }
    
    try {
        const data = await searchPatients(query);
        const tbody = document.getElementById('patientsList');
        
        if (data.patients && data.patients.length > 0) {
            let html = '';
            data.patients.forEach(patient => {
                const badge = patient.is_active ? 
                    '<span class="badge badge-active">Active</span>' : 
                    '<span class="badge badge-inactive">Inactive</span>';
                    
                html += `
                    <tr>
                        <td>${patient.id}</td>
                        <td><strong>${patient.name}</strong></td>
                        <td>${patient.email || '-'}</td>
                        <td>${patient.phone}</td>
                        <td>${patient.blood_group || '-'}</td>
                        <td>${badge}</td>
                        <td>
                            <div class="action-buttons">
                                <button class="btn btn-sm btn-info" onclick="editPatient(${patient.id})">
                                    <i class="fas fa-edit"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="confirmDeletePatient(${patient.id})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                `;
            });
            tbody.innerHTML = html;
        }
    } catch (error) {
        console.error('Error searching:', error);
    }
}

function filterPatients() {
    // Implementation for filtering
    loadPatients(1);
}

function openPatientModal() {
    document.getElementById('patientId').value = '';
    document.getElementById('patientForm').reset();
    new bootstrap.Modal(document.getElementById('patientModal')).show();
}

async function editPatient(id) {
    try {
        const response = await getPatientById(id);
        document.getElementById('patientId').value = response.patient.id;
        document.getElementById('patientName').value = response.patient.name;
        document.getElementById('patientEmail').value = response.patient.email || '';
        document.getElementById('patientPhone').value = response.patient.phone;
        document.getElementById('patientDOB').value = response.patient.date_of_birth || '';
        document.getElementById('patientGender').value = response.patient.gender || '';
        document.getElementById('patientBlood').value = response.patient.blood_group || '';
        document.getElementById('patientEmergency').value = response.patient.emergency_contact || '';
        
        new bootstrap.Modal(document.getElementById('patientModal')).show();
    } catch (error) {
        console.error('Error loading patient:', error);
    }
}

async function savePatient() {
    try {
        const id = document.getElementById('patientId').value;
        const data = {
            name: document.getElementById('patientName').value,
            email: document.getElementById('patientEmail').value,
            phone: document.getElementById('patientPhone').value,
            date_of_birth: document.getElementById('patientDOB').value,
            gender: document.getElementById('patientGender').value,
            blood_group: document.getElementById('patientBlood').value,
            emergency_contact: document.getElementById('patientEmergency').value
        };

        if (id) {
            await updatePatient(id, data);
            showAlert('Patient updated successfully!');
        } else {
            await createPatient(data);
            showAlert('Patient created successfully!');
        }

        bootstrap.Modal.getInstance(document.getElementById('patientModal')).hide();
        loadPatients(1);
    } catch (error) {
        console.error('Error saving patient:', error);
    }
}

async function confirmDeletePatient(id) {
    if (confirm('Are you sure you want to delete this patient?')) {
        try {
            await deletePatient(id);
            showAlert('Patient deleted successfully!');
            loadPatients(1);
        } catch (error) {
            console.error('Error deleting patient:', error);
        }
    }
}

// Doctor Functions
async function loadDepartments() {
    try {
        const data = await getAllDepartments(1, 100);
        allDepartments = data.departments || [];
        
        // Load department filter
        const deptFilter = document.getElementById('departmentFilter');
        if (deptFilter) {
            deptFilter.innerHTML = '<option value="">All Departments</option>';
            allDepartments.forEach(dept => {
                deptFilter.innerHTML += `<option value="${dept.id}">${dept.name}</option>`;
            });
        }

        // Load doctor dept select
        const doctorDept = document.getElementById('doctorDept');
        if (doctorDept) {
            doctorDept.innerHTML = '';
            allDepartments.forEach(dept => {
                doctorDept.innerHTML += `<option value="${dept.id}">${dept.name}</option>`;
            });
        }
    } catch (error) {
        console.error('Error loading departments:', error);
    }
}

async function loadDoctors(page = 1) {
    try {
        const data = await getAllDoctors(page, 10);
        const tbody = document.getElementById('doctorsList');
        
        if (data.doctors && data.doctors.length > 0) {
            let html = '';
            data.doctors.forEach(doctor => {
                const badge = doctor.is_available ? 
                    '<span class="badge bg-success">Available</span>' : 
                    '<span class="badge bg-danger">Unavailable</span>';
                    
                html += `
                    <tr>
                        <td>${doctor.id}</td>
                        <td><strong>${doctor.name}</strong></td>
                        <td>${doctor.email}</td>
                        <td>${doctor.specialization}</td>
                        <td>${doctor.department_name}</td>
                        <td>${doctor.experience_years || '-'} years</td>
                        <td>${badge}</td>
                        <td>
                            <div class="action-buttons">
                                <button class="btn btn-sm btn-info" onclick="editDoctor(${doctor.id})">
                                    <i class="fas fa-edit"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="confirmDeleteDoctor(${doctor.id})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                `;
            });
            tbody.innerHTML = html;
            setupPagination('doctorPagination', data.pages, page, (newPage) => loadDoctors(newPage));
        }
    } catch (error) {
        console.error('Error loading doctors:', error);
    }
}

function filterDoctors() {
    loadDoctors(1);
}

function openDoctorModal() {
    document.getElementById('doctorId').value = '';
    document.getElementById('doctorForm').reset();
    new bootstrap.Modal(document.getElementById('doctorModal')).show();
}

async function editDoctor(id) {
    try {
        const response = await getDoctorById(id);
        document.getElementById('doctorId').value = response.doctor.id;
        document.getElementById('doctorName').value = response.doctor.name;
        document.getElementById('doctorEmail').value = response.doctor.email;
        document.getElementById('doctorPhone').value = response.doctor.phone || '';
        document.getElementById('doctorSpecialization').value = response.doctor.specialization;
        document.getElementById('doctorDept').value = response.doctor.department_id;
        document.getElementById('doctorLicense').value = response.doctor.license_number;
        document.getElementById('doctorExp').value = response.doctor.experience_years || '';
        document.getElementById('doctorAvailable').checked = response.doctor.is_available;
        
        new bootstrap.Modal(document.getElementById('doctorModal')).show();
    } catch (error) {
        console.error('Error loading doctor:', error);
    }
}

async function saveDoctor() {
    try {
        const id = document.getElementById('doctorId').value;
        const data = {
            name: document.getElementById('doctorName').value,
            email: document.getElementById('doctorEmail').value,
            phone: document.getElementById('doctorPhone').value,
            specialization: document.getElementById('doctorSpecialization').value,
            department_id: parseInt(document.getElementById('doctorDept').value),
            license_number: document.getElementById('doctorLicense').value,
            experience_years: parseInt(document.getElementById('doctorExp').value) || 0,
            is_available: document.getElementById('doctorAvailable').checked
        };

        if (id) {
            await updateDoctor(id, data);
            showAlert('Doctor updated successfully!');
        } else {
            await createDoctor(data);
            showAlert('Doctor created successfully!');
        }

        bootstrap.Modal.getInstance(document.getElementById('doctorModal')).hide();
        loadDoctors(1);
    } catch (error) {
        console.error('Error saving doctor:', error);
    }
}

async function confirmDeleteDoctor(id) {
    if (confirm('Are you sure you want to delete this doctor?')) {
        try {
            await deleteDoctor(id);
            showAlert('Doctor deleted successfully!');
            loadDoctors(1);
        } catch (error) {
            console.error('Error deleting doctor:', error);
        }
    }
}

// Appointment Functions
async function loadAppointments(status = null) {
    try {
        const filters = status ? { status: status } : {};
        const data = await getAllAppointments(1, 10, filters);
        const tbody = document.getElementById('appointmentsList');
        
        if (data.appointments && data.appointments.length > 0) {
            let html = '';
            data.appointments.forEach(apt => {
                const date = new Date(apt.appointment_date);
                const statusBadge = `<span class="badge badge-${apt.status}">${apt.status.toUpperCase()}</span>`;
                
                html += `
                    <tr>
                        <td>${apt.id}</td>
                        <td>${apt.patient_name}</td>
                        <td>${apt.doctor_name}</td>
                        <td>${date.toLocaleDateString()} ${date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</td>
                        <td>${apt.duration_minutes} min</td>
                        <td>${apt.reason_for_visit || '-'}</td>
                        <td>${statusBadge}</td>
                        <td>
                            <div class="action-buttons">
                                <button class="btn btn-sm btn-info" onclick="editAppointment(${apt.id})">
                                    <i class="fas fa-edit"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="confirmDeleteAppointment(${apt.id})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                `;
            });
            tbody.innerHTML = html;
        }
    } catch (error) {
        console.error('Error loading appointments:', error);
    }
}

function filterAppointments() {
    const status = document.getElementById('appointmentFilter').value;
    loadAppointments(status || null);
}

async function openAppointmentModal() {
    // Load patients and doctors
    try {
        const patientsData = await getAllPatients(1, 100);
        const doctorsData = await getAllDoctors(1, 100);
        
        const patientSelect = document.getElementById('appointmentPatient');
        const doctorSelect = document.getElementById('appointmentDoctor');
        
        patientSelect.innerHTML = '<option value="">Select Patient</option>';
        if (patientsData.patients) {
            patientsData.patients.forEach(p => {
                patientSelect.innerHTML += `<option value="${p.id}">${p.name}</option>`;
            });
        }
        
        doctorSelect.innerHTML = '<option value="">Select Doctor</option>';
        if (doctorsData.doctors) {
            doctorsData.doctors.forEach(d => {
                doctorSelect.innerHTML += `<option value="${d.id}">${d.name}</option>`;
            });
        }
    } catch (error) {
        console.error('Error loading data:', error);
    }
    
    document.getElementById('appointmentId').value = '';
    document.getElementById('appointmentForm').reset();
    new bootstrap.Modal(document.getElementById('appointmentModal')).show();
}

async function editAppointment(id) {
    try {
        const response = await getAppointmentById(id);
        
        // Load selects first
        await openAppointmentModal();
        
        document.getElementById('appointmentId').value = response.appointment.id;
        document.getElementById('appointmentPatient').value = response.appointment.patient_id;
        document.getElementById('appointmentDoctor').value = response.appointment.doctor_id;
        
        const date = new Date(response.appointment.appointment_date);
        const dateStr = date.toISOString().slice(0, 16);
        document.getElementById('appointmentDate').value = dateStr;
        
        document.getElementById('appointmentDuration').value = response.appointment.duration_minutes;
        document.getElementById('appointmentReason').value = response.appointment.reason_for_visit || '';
        document.getElementById('appointmentStatus').value = response.appointment.status;
    } catch (error) {
        console.error('Error loading appointment:', error);
    }
}

async function saveAppointment() {
    try {
        const id = document.getElementById('appointmentId').value;
        const data = {
            patient_id: parseInt(document.getElementById('appointmentPatient').value),
            doctor_id: parseInt(document.getElementById('appointmentDoctor').value),
            appointment_date: new Date(document.getElementById('appointmentDate').value).toISOString(),
            duration_minutes: parseInt(document.getElementById('appointmentDuration').value),
            reason_for_visit: document.getElementById('appointmentReason').value,
            status: document.getElementById('appointmentStatus').value
        };

        if (id) {
            await updateAppointment(id, data);
            showAlert('Appointment updated successfully!');
        } else {
            await createAppointment(data);
            showAlert('Appointment booked successfully!');
        }

        bootstrap.Modal.getInstance(document.getElementById('appointmentModal')).hide();
        loadAppointments();
    } catch (error) {
        console.error('Error saving appointment:', error);
    }
}

async function confirmDeleteAppointment(id) {
    if (confirm('Are you sure you want to delete this appointment?')) {
        try {
            await deleteAppointment(id);
            showAlert('Appointment deleted successfully!');
            loadAppointments();
        } catch (error) {
            console.error('Error deleting appointment:', error);
        }
    }
}

// Department Functions
async function loadDepartmentsCards() {
    try {
        const data = await getAllDepartments(1, 100);
        const container = document.getElementById('departmentsList');
        
        if (data.departments && data.departments.length > 0) {
            let html = '';
            data.departments.forEach(dept => {
                html += `
                    <div class="col-md-4 mb-4">
                        <div class="dept-card">
                            <h5><i class="fas fa-hospital"></i> ${dept.name}</h5>
                            <p>${dept.description || 'No description'}</p>
                            <small class="text-muted">Head: ${dept.head_of_department || 'N/A'}</small>
                            <div class="mt-3 action-buttons">
                                <button class="btn btn-sm btn-info" onclick="editDepartment(${dept.id})">
                                    <i class="fas fa-edit"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="confirmDeleteDepartment(${dept.id})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (error) {
        console.error('Error loading departments:', error);
    }
}

function openDepartmentModal() {
    document.getElementById('departmentId').value = '';
    document.getElementById('departmentForm').reset();
    new bootstrap.Modal(document.getElementById('departmentModal')).show();
}

async function editDepartment(id) {
    try {
        const response = await getDepartmentById(id);
        document.getElementById('departmentId').value = response.department.id;
        document.getElementById('departmentName').value = response.department.name;
        document.getElementById('departmentDesc').value = response.department.description || '';
        document.getElementById('departmentHead').value = response.department.head_of_department || '';
        
        new bootstrap.Modal(document.getElementById('departmentModal')).show();
    } catch (error) {
        console.error('Error loading department:', error);
    }
}

async function saveDepartment() {
    try {
        const id = document.getElementById('departmentId').value;
        const data = {
            name: document.getElementById('departmentName').value,
            description: document.getElementById('departmentDesc').value,
            head_of_department: document.getElementById('departmentHead').value
        };

        if (id) {
            await updateDepartment(id, data);
            showAlert('Department updated successfully!');
        } else {
            await createDepartment(data);
            showAlert('Department created successfully!');
        }

        bootstrap.Modal.getInstance(document.getElementById('departmentModal')).hide();
        loadDepartmentsCards();
        loadDepartments(); // Reload department list for selects
    } catch (error) {
        console.error('Error saving department:', error);
    }
}

async function confirmDeleteDepartment(id) {
    if (confirm('Are you sure you want to delete this department?')) {
        try {
            await deleteDepartment(id);
            showAlert('Department deleted successfully!');
            loadDepartmentsCards();
            loadDepartments();
        } catch (error) {
            console.error('Error deleting department:', error);
        }
    }
}

// Staff Functions
async function loadStaff(page = 1) {
    try {
        const data = await getAllStaff(page, 10);
        const tbody = document.getElementById('staffList');
        
        if (data.staff && data.staff.length > 0) {
            let html = '';
            data.staff.forEach(member => {
                const badge = member.is_active ? 
                    '<span class="badge badge-active">Active</span>' : 
                    '<span class="badge badge-inactive">Inactive</span>';
                    
                html += `
                    <tr>
                        <td>${member.id}</td>
                        <td><strong>${member.name}</strong></td>
                        <td>${member.email}</td>
                        <td>${member.position}</td>
                        <td>${member.department || '-'}</td>
                        <td>$${member.salary ? member.salary.toLocaleString() : '0'}</td>
                        <td>${badge}</td>
                        <td>
                            <div class="action-buttons">
                                <button class="btn btn-sm btn-info" onclick="editStaff(${member.id})">
                                    <i class="fas fa-edit"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="confirmDeleteStaff(${member.id})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                `;
            });
            tbody.innerHTML = html;
            setupPagination('staffPagination', data.pages, page, (newPage) => loadStaff(newPage));
        }
    } catch (error) {
        console.error('Error loading staff:', error);
    }
}

function searchStaff() {
    // Implementation for searching staff
    loadStaff(1);
}

function openStaffModal() {
    document.getElementById('staffId').value = '';
    document.getElementById('staffForm').reset();
    new bootstrap.Modal(document.getElementById('staffModal')).show();
}

async function editStaff(id) {
    try {
        const response = await getStaffById(id);
        document.getElementById('staffId').value = response.staff.id;
        document.getElementById('staffName').value = response.staff.name;
        document.getElementById('staffEmail').value = response.staff.email;
        document.getElementById('staffPhone').value = response.staff.phone || '';
        document.getElementById('staffPosition').value = response.staff.position;
        document.getElementById('staffDept').value = response.staff.department || '';
        document.getElementById('staffEmpId').value = response.staff.employee_id;
        document.getElementById('staffSalary').value = response.staff.salary || '';
        
        new bootstrap.Modal(document.getElementById('staffModal')).show();
    } catch (error) {
        console.error('Error loading staff:', error);
    }
}

async function saveStaff() {
    try {
        const id = document.getElementById('staffId').value;
        const data = {
            name: document.getElementById('staffName').value,
            email: document.getElementById('staffEmail').value,
            phone: document.getElementById('staffPhone').value,
            position: document.getElementById('staffPosition').value,
            department: document.getElementById('staffDept').value,
            employee_id: document.getElementById('staffEmpId').value,
            salary: parseFloat(document.getElementById('staffSalary').value) || 0
        };

        if (id) {
            await updateStaff(id, data);
            showAlert('Staff updated successfully!');
        } else {
            await createStaff(data);
            showAlert('Staff created successfully!');
        }

        bootstrap.Modal.getInstance(document.getElementById('staffModal')).hide();
        loadStaff(1);
    } catch (error) {
        console.error('Error saving staff:', error);
    }
}

async function confirmDeleteStaff(id) {
    if (confirm('Are you sure you want to delete this staff member?')) {
        try {
            await deleteStaff(id);
            showAlert('Staff deleted successfully!');
            loadStaff(1);
        } catch (error) {
            console.error('Error deleting staff:', error);
        }
    }
}

// Pagination Helper
function setupPagination(elementId, totalPages, currentPage, pageCallback) {
    const paginationElement = document.getElementById(elementId);
    let html = '';

    // Previous button
    html += `<li class="page-item ${currentPage === 1 ? 'disabled' : ''}">
        <a class="page-link" href="#" onclick="event.preventDefault(); ${currentPage > 1 ? `${pageCallback.toString().match(/\w+/)[0]}(${currentPage - 1})` : ''}">&laquo;</a>
    </li>`;

    // Page numbers
    for (let i = 1; i <= totalPages; i++) {
        html += `<li class="page-item ${i === currentPage ? 'active' : ''}">
            <a class="page-link" href="#" onclick="event.preventDefault(); ${pageCallback.toString().match(/\w+/)[0]}(${i})">${i}</a>
        </li>`;
    }

    // Next button
    html += `<li class="page-item ${currentPage === totalPages ? 'disabled' : ''}">
        <a class="page-link" href="#" onclick="event.preventDefault(); ${currentPage < totalPages ? `${pageCallback.toString().match(/\w+/)[0]}(${currentPage + 1})` : ''}">&raquo;</a>
    </li>`;

    paginationElement.innerHTML = html;
}
