// API Communication Layer
const API_BASE_URL = '/api';

// Helper function to show loading state
function showLoading(show = true) {
    const loader = document.getElementById('loading');
    if (show) {
        loader.classList.remove('d-none');
    } else {
        loader.classList.add('d-none');
    }
}

// Helper function to show alerts
function showAlert(message, type = 'success') {
    const alertContainer = document.getElementById('alertContainer');
    const alertId = 'alert-' + Date.now();
    
    const alertHTML = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            <i class="fas fa-check-circle"></i> ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    alertContainer.innerHTML += alertHTML;
    
    setTimeout(() => {
        const element = document.getElementById(alertId);
        if (element) {
            element.remove();
        }
    }, 5000);
}

// Generic fetch wrapper
async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        showLoading(true);
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const responseData = await response.json();

        if (!response.ok) {
            throw new Error(responseData.error || 'An error occurred');
        }

        return responseData;
    } catch (error) {
        showAlert(`Error: ${error.message}`, 'error');
        throw error;
    } finally {
        showLoading(false);
    }
}

// Statistics
async function getStatistics() {
    try {
        return await apiCall('/statistics');
    } catch (error) {
        console.error('Error fetching statistics:', error);
        return null;
    }
}

// Patients
async function getAllPatients(page = 1, perPage = 10) {
    return await apiCall(`/patients?page=${page}&per_page=${perPage}`);
}

async function getPatientById(id) {
    return await apiCall(`/patients/${id}`);
}

async function createPatient(data) {
    return await apiCall('/patients', 'POST', data);
}

async function updatePatient(id, data) {
    return await apiCall(`/patients/${id}`, 'PUT', data);
}

async function deletePatient(id) {
    return await apiCall(`/patients/${id}`, 'DELETE');
}

async function searchPatients(query) {
    return await apiCall(`/patients/search?query=${encodeURIComponent(query)}`);
}

// Doctors
async function getAllDoctors(page = 1, perPage = 10, deptId = null) {
    let endpoint = `/doctors?page=${page}&per_page=${perPage}`;
    if (deptId) {
        endpoint += `&department_id=${deptId}`;
    }
    return await apiCall(endpoint);
}

async function getDoctorById(id) {
    return await apiCall(`/doctors/${id}`);
}

async function createDoctor(data) {
    return await apiCall('/doctors', 'POST', data);
}

async function updateDoctor(id, data) {
    return await apiCall(`/doctors/${id}`, 'PUT', data);
}

async function deleteDoctor(id) {
    return await apiCall(`/doctors/${id}`, 'DELETE');
}

async function getAvailableDoctors() {
    return await apiCall('/doctors/available');
}

async function getDoctorsBySpecialization(spec) {
    return await apiCall(`/doctors/specialization/${spec}`);
}

// Appointments
async function getAllAppointments(page = 1, perPage = 10, filters = {}) {
    let endpoint = `/appointments?page=${page}&per_page=${perPage}`;
    if (filters.status) {
        endpoint += `&status=${filters.status}`;
    }
    if (filters.patientId) {
        endpoint += `&patient_id=${filters.patientId}`;
    }
    if (filters.doctorId) {
        endpoint += `&doctor_id=${filters.doctorId}`;
    }
    return await apiCall(endpoint);
}

async function getAppointmentById(id) {
    return await apiCall(`/appointments/${id}`);
}

async function createAppointment(data) {
    return await apiCall('/appointments', 'POST', data);
}

async function updateAppointment(id, data) {
    return await apiCall(`/appointments/${id}`, 'PUT', data);
}

async function cancelAppointment(id) {
    return await apiCall(`/appointments/${id}/cancel`, 'PUT');
}

async function completeAppointment(id, data) {
    return await apiCall(`/appointments/${id}/complete`, 'PUT', data);
}

async function deleteAppointment(id) {
    return await apiCall(`/appointments/${id}`, 'DELETE');
}

async function getUpcomingAppointments(filters = {}) {
    let endpoint = '/appointments/upcoming';
    let params = [];
    if (filters.doctorId) params.push(`doctor_id=${filters.doctorId}`);
    if (filters.patientId) params.push(`patient_id=${filters.patientId}`);
    if (params.length > 0) endpoint += '?' + params.join('&');
    return await apiCall(endpoint);
}

// Departments
async function getAllDepartments(page = 1, perPage = 10) {
    return await apiCall(`/departments?page=${page}&per_page=${perPage}`);
}

async function getDepartmentById(id) {
    return await apiCall(`/departments/${id}`);
}

async function createDepartment(data) {
    return await apiCall('/departments', 'POST', data);
}

async function updateDepartment(id, data) {
    return await apiCall(`/departments/${id}`, 'PUT', data);
}

async function deleteDepartment(id) {
    return await apiCall(`/departments/${id}`, 'DELETE');
}

// Staff
async function getAllStaff(page = 1, perPage = 10, filters = {}) {
    let endpoint = `/staff?page=${page}&per_page=${perPage}`;
    if (filters.department) {
        endpoint += `&department=${filters.department}`;
    }
    if (filters.position) {
        endpoint += `&position=${filters.position}`;
    }
    return await apiCall(endpoint);
}

async function getStaffById(id) {
    return await apiCall(`/staff/${id}`);
}

async function createStaff(data) {
    return await apiCall('/staff', 'POST', data);
}

async function updateStaff(id, data) {
    return await apiCall(`/staff/${id}`, 'PUT', data);
}

async function deleteStaff(id) {
    return await apiCall(`/staff/${id}`, 'DELETE');
}

async function getStaffByDepartment(dept) {
    return await apiCall(`/staff/department/${dept}`);
}
