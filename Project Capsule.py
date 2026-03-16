HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Medication Viewing System V1.0.0</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=yes">
    
    <!-- Google Fonts & Icons -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700&family=Roboto+Mono:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <style>
        :root {
            --primary: #3b82f6;
            --primary-dark: #2563eb;
            --secondary: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --dark: #1f2937;
            --light: #f9fafb;
            --gray: #6b7280;
            --gradient-1: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --gradient-2: linear-gradient(135deg, #3b82f6 0%, #10b981 100%);
            --edit-gradient: linear-gradient(135deg, #fbbf24, #f59e0b);
            --delete-gradient: linear-gradient(135deg, #ef4444, #dc2626);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 12px;
            color: var(--dark);
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        .header {
            text-align: center;
            margin-bottom: 16px;
        }

        .header h1 {
            font-family: 'Poppins', sans-serif;
            font-size: clamp(1.4rem, 6vw, 2.2rem);
            font-weight: 700;
            background: linear-gradient(135deg, #fff 0%, #e0e7ff 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 4px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            flex-wrap: wrap;
        }

        .version-badge {
            background: linear-gradient(135deg, #3b82f6, #10b981);
            padding: 6px 16px;
            border-radius: 30px;
            font-size: 0.8rem;
            color: white;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            margin-top: 8px;
            font-weight: 600;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }

        .nav-buttons {
            margin-top: 10px;
            display: flex;
            gap: 10px;
            justify-content: center;
        }

        .nav-btn {
            background: var(--secondary);
            color: white;
            padding: 8px 20px;
            border-radius: 20px;
            text-decoration: none;
            font-size: 14px;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            transition: all 0.2s;
        }

        .nav-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }

        .nav-btn.primary {
            background: var(--primary);
        }

        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            overflow: hidden;
            margin-bottom: 16px;
        }

        .card-header {
            padding: 14px 16px;
            background: var(--gradient-2);
            color: white;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 8px;
        }

        .card-header h2 {
            font-family: 'Poppins', sans-serif;
            font-size: clamp(1.1rem, 4vw, 1.4rem);
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .card-body {
            padding: 14px;
        }

 /* Video Container - Responsive with proper sizing */
.video-container {
    background: var(--dark);
    border-radius: 14px;
    overflow: hidden;
    position: relative;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
    width: 100%;
    max-width: 800px; /* Increased max-width for larger screens */
    margin: 0 auto;
}

/* Maintain aspect ratio based on screen size */
.video-container {
    aspect-ratio: 16/9; /* Default for larger screens */
}

@media (max-width: 768px) {
    .video-container {
        aspect-ratio: 4/3; /* More square on mobile for better visibility */
    }
}

.video-container img {
    width: 100%;
    height: 100%;
    object-fit: contain; /* This ensures the entire image is visible */
    display: block;
    background-color: #1a1a1a; /* Dark background for letterboxing */
}

/* Optional: Add a subtle border to see the frame better */
.video-container img {
    border: 1px solid rgba(255, 255, 255, 0.1);
}
        .live-widget {
            background: linear-gradient(135deg, #1f2937, #111827);
            border-radius: 50px;
            padding: 12px 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 8px;
            border: 1px solid rgba(255,255,255,0.1);
        }

        .live-indicator {
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(239, 68, 68, 0.15);
            padding: 8px 16px;
            border-radius: 40px;
            color: #ef4444;
            font-weight: 600;
            font-size: 0.9rem;
        }

        .live-indicator i {
            animation: pulse 1.5s infinite;
        }

        .patient-status {
            display: flex;
            align-items: center;
            background: rgba(255,255,255,0.1);
            padding: 8px 16px;
            border-radius: 40px;
            color: white;
            font-size: 0.9rem;
        }

        .patient-status.detected i {
            color: #10b981;
        }

        .patient-status.not-detected i {
            color: #ef4444;
        }

        @keyframes pulse {
            0% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.4; transform: scale(1.2); }
            100% { opacity: 1; transform: scale(1); }
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
            gap: 8px;
            margin-bottom: 16px;
        }

        .stat-item {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.9) 0%, rgba(16, 185, 129, 0.9) 100%);
            color: white;
            padding: 10px 8px;
            border-radius: 14px;
            text-align: center;
            cursor: pointer;
            transition: transform 0.2s;
        }

        .stat-item:hover {
            transform: translateY(-2px);
        }

        .stat-item i {
            font-size: 1.3rem;
            margin-bottom: 4px;
        }

        .stat-value {
            font-size: 1.2rem;
            font-weight: 700;
            font-family: 'Roboto Mono', monospace;
        }

        .stat-label {
            font-size: 0.7rem;
            opacity: 0.9;
            text-transform: uppercase;
        }

        .medication-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
            margin-top: 12px;
        }

        .medication-item {
            background: white;
            border-radius: 16px;
            padding: 14px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }

        .med-item-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 10px;
            flex-wrap: wrap;
            gap: 8px;
        }

        .med-time-badge {
            background: var(--gradient-1);
            color: white;
            padding: 6px 14px;
            border-radius: 30px;
            font-weight: 600;
            font-size: 0.9rem;
            font-family: 'Roboto Mono', monospace;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }

        .med-item-body {
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-bottom: 12px;
        }

        .med-name {
            font-size: 1.1rem;
            font-weight: 600;
            color: var(--primary-dark);
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .med-person {
            font-size: 0.95rem;
            color: var(--secondary);
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .med-details {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }

        .med-detail-tag {
            background: rgba(59, 130, 246, 0.1);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8rem;
            color: var(--primary-dark);
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .med-notes {
            background: #f3f4f6;
            padding: 8px 12px;
            border-radius: 12px;
            font-size: 0.85rem;
            color: var(--gray);
            font-style: italic;
        }

        .med-item-actions {
            display: flex;
            gap: 8px;
            margin-top: 8px;
        }

        .med-item-actions button {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 12px;
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }

        .btn-edit {
            background: var(--edit-gradient);
            color: white;
        }

        .btn-delete {
            background: var(--delete-gradient);
            color: white;
        }

        .desktop-table {
            display: none;
        }

        @media (min-width: 768px) {
            .medication-list {
                display: none;
            }
            .desktop-table {
                display: block;
                overflow-x: auto;
                border-radius: 16px;
                background: white;
                box-shadow: 0 4px 12px rgba(0,0,0,0.05);
            }
            
            table {
                width: 100%;
                border-collapse: collapse;
                background: white;
                min-width: 800px;
            }

            th {
                background: var(--gradient-1);
                color: white;
                font-weight: 600;
                font-size: 0.9rem;
                padding: 15px 12px;
                text-align: left;
            }

            td {
                padding: 14px 12px;
                border-bottom: 1px solid #e5e7eb;
                font-size: 0.95rem;
                vertical-align: middle;
            }

            tr:hover td {
                background: rgba(59, 130, 246, 0.05);
            }

            .med-person {
                font-size: 0.85rem;
                color: var(--secondary);
            }

            .time-badge {
                background: var(--gradient-1);
                color: white;
                padding: 4px 10px;
                border-radius: 20px;
                font-size: 0.85rem;
                display: inline-block;
            }
        }

        .btn {
            padding: 10px 16px;
            border: none;
            border-radius: 12px;
            font-size: 0.9rem;
            font-weight: 500;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            min-height: 44px;
        }

        .btn-primary {
            background: var(--gradient-2);
            color: white;
        }

        .fab {
            position: fixed;
            bottom: 24px;
            right: 24px;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: var(--gradient-2);
            color: white;
            border: none;
            font-size: 1.5rem;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 100;
        }

        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.6);
            backdrop-filter: blur(5px);
            overflow-y: auto;
            padding: 12px;
        }

        .modal-content {
            background: white;
            margin: 10px auto;
            padding: 24px;
            border-radius: 24px;
            width: 95%;
            max-width: 500px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
        }

        .form-group {
            margin-bottom: 16px;
        }

        .form-group label {
            display: block;
            margin-bottom: 6px;
            font-weight: 500;
            color: var(--dark);
        }

        .form-group input,
        .form-group textarea {
            width: 100%;
            padding: 14px;
            border: 2px solid #e5e7eb;
            border-radius: 14px;
            font-size: 16px;
        }

        .time-input-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }

        .modal-buttons {
            display: flex;
            gap: 12px;
            justify-content: flex-end;
            margin-top: 24px;
        }

        .modal-buttons button {
            padding: 14px 24px;
            border: none;
            border-radius: 14px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            flex: 1;
        }

        .btn-confirm {
            background: var(--gradient-2);
            color: white;
        }

        .btn-cancel {
            background: linear-gradient(135deg, var(--danger) 0%, #dc2626 100%);
            color: white;
        }

        .toast {
            position: fixed;
            bottom: 24px;
            left: 50%;
            transform: translateX(-50%);
            background: var(--dark);
            color: white;
            padding: 14px 28px;
            border-radius: 40px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            z-index: 1000;
            display: none;
            align-items: center;
            gap: 10px;
        }

        .toast.show {
            display: flex;
        }

        .toast.success {
            background: var(--secondary);
        }

        .toast.error {
            background: var(--danger);
        }

        .developer-list {
            list-style: none;
            margin: 15px 0;
        }

        .developer-list li {
            padding: 10px 0;
            border-bottom: 1px solid #e5e7eb;
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 0.9rem;
        }

        .dev-name {
            width: 260px;
            display: inline-block;
        }

        .empty-state {
            text-align: center;
            padding: 40px 20px;
            color: var(--gray);
        }

        .empty-state i {
            font-size: 3.5rem;
            margin-bottom: 16px;
            color: var(--primary);
        }

        .warning-icon {
            font-size: 3.5rem;
            color: var(--warning);
            text-align: center;
            margin: 20px 0;
        }

        .med-details {
            background: #f3f4f6;
            padding: 16px;
            border-radius: 16px;
            margin: 16px 0;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>
                <i class="fas fa-pills"></i>
                <span>Project Capsule</span>
            </h1>
            <div class="version-badge">
                <i class="fas fa-tag"></i>
                Version 1.0.0
            </div>
            <div class="nav-buttons">
                <a href="/logs" class="nav-btn primary">
                    <i class="fas fa-history"></i> View Logs
                </a>
                <button class="nav-btn" onclick="showInfo()">
                    <i class="fas fa-info-circle"></i> About
                </button>
            </div>
        </div>

        <div class="stats-grid">
            <div class="stat-item" onclick="window.location.href='/'">
                <i class="fas fa-clock"></i>
                <div class="stat-value" id="currentTime"></div>
                <div class="stat-label">Current Time</div>
            </div>
            <div class="stat-item" onclick="window.location.href='/'">
                <i class="fas fa-calendar"></i>
                <div class="stat-value" id="currentDate"></div>
                <div class="stat-label">Today's Date</div>
            </div>
            <div class="stat-item" onclick="window.location.href='/'">
                <i class="fas fa-pills"></i>
                <div class="stat-value">{{ times|length }}</div>
                <div class="stat-label">Medications</div>
            </div>
            <div class="stat-item" onclick="window.location.href='/logs'">
                <i class="fas fa-history"></i>
                <div class="stat-value" id="todayLogs">{{ stats.today_logs if stats else 0 }}</div>
                <div class="stat-label">Today's Logs</div>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <h2><i class="fas fa-camera"></i> Live Monitoring</h2>
            </div>
            <div class="card-body">
                <div class="video-container">
                    <img src="/video" alt="Medication Monitoring Feed" id="videoFeed">
                </div>
                
                <div class="live-widget">
                    <div class="live-left">
                        <div class="live-indicator">
                            <i class="fas fa-circle"></i>
                            <span>LIVE</span>
                        </div>
                        <div class="patient-status" id="patientStatus">
                            <i class="fas fa-user"></i>
                            <span>Checking...</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <h2><i class="fas fa-clock"></i> Schedule</h2>
                <button class="btn btn-primary desktop-add-btn" onclick="openModal('add')">
                    <i class="fas fa-plus"></i> Add Medication
                </button>
            </div>
            <div class="card-body">
                <div class="medication-list">
                    {% if times %}
                        {% for t in times %}
                        <div class="medication-item">
                            <div class="med-item-header">
                                <span class="med-time-badge">
                                    <i class="fas fa-clock"></i>
                                    {{ "%02d:%02d"|format(t['hour'], t['minute']) }}
                                </span>
                            </div>
                            <div class="med-item-body">
                                <div class="med-name">
                                    <i class="fas fa-pills"></i>
                                    {{ t['medication_name'] }}
                                </div>
                                <div class="med-person">
                                    <i class="fas fa-user"></i>
                                    {{ t['person_name'] if t['person_name'] else 'Unknown' }}
                                </div>
                                <div class="med-details">
                                    <span class="med-detail-tag">
                                        <i class="fas fa-flask"></i>
                                        {{ t['dosage'] }}
                                    </span>
                                </div>
                                {% if t['notes'] %}
                                <div class="med-notes">
                                    <i class="fas fa-sticky-note"></i>
                                    {{ t['notes'] }}
                                </div>
                                {% endif %}
                            </div>
                            <div class="med-item-actions">
                                <button class="btn-edit" onclick="openModal('update', {{ t['id'] }}, {{ t['hour'] }}, {{ t['minute'] }}, '{{ t['medication_name'] }}', '{{ t['dosage'] }}', '{{ t['person_name'] }}', '{{ t['notes'] }}')">
                                    <i class="fas fa-edit"></i> Edit
                                </button>
                                <button class="btn-delete" onclick="openDeleteModal({{ t['id'] }}, '{{ t['medication_name'] }}', '{{ "%02d:%02d"|format(t['hour'], t['minute']) }}')">
                                    <i class="fas fa-trash"></i> Delete
                                </button>
                            </div>
                        </div>
                        {% endfor %}
                    {% else %}
                        <div class="empty-state">
                            <i class="fas fa-clock"></i>
                            <p>No medications scheduled. Tap + to add!</p>
                        </div>
                    {% endif %}
                </div>

                <div class="desktop-table">
                    <table>
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Time</th>
                                <th>Medication</th>
                                <th>Dosage</th>
                                <th>Person</th>
                                <th>Notes</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% if times %}
                                {% for t in times %}
                                <tr>
                                    <td><span class="time-badge">{{ loop.index }}</span></td>
                                    <td><strong>{{ "%02d:%02d"|format(t['hour'], t['minute']) }}</strong></td>
                                    <td>{{ t['medication_name'] }}</td>
                                    <td>{{ t['dosage'] }}</td>
                                    <td><span class="med-person">{{ t['person_name'] if t['person_name'] else 'Unknown' }}</span></td>
                                    <td><small>{{ t['notes'] }}</small></td>
                                    <td>
                                        <button class="btn-edit" onclick="openModal('update', {{ t['id'] }}, {{ t['hour'] }}, {{ t['minute'] }}, '{{ t['medication_name'] }}', '{{ t['dosage'] }}', '{{ t['person_name'] }}', '{{ t['notes'] }}')">
                                            <i class="fas fa-edit"></i>
                                        </button>
                                        <button class="btn-delete" onclick="openDeleteModal({{ t['id'] }}, '{{ t['medication_name'] }}', '{{ "%02d:%02d"|format(t['hour'], t['minute']) }}')">
                                            <i class="fas fa-trash"></i>
                                        </button>
                                    </td>
                                </tr>
                                {% endfor %}
                            {% else %}
                                <tr>
                                    <td colspan="7">
                                        <div class="empty-state">
                                            <i class="fas fa-clock"></i>
                                            <p>No medications scheduled. Click "Add Medication" to get started!</p>
                                        </div>
                                    </td>
                                </tr>
                            {% endif %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>

    <button class="fab" onclick="openModal('add')">
        <i class="fas fa-plus"></i>
    </button>

    <div id="medicationModal" class="modal">
        <div class="modal-content">
            <h3 id="modalTitle"><i class="fas fa-plus"></i> Add Medication</h3>
            <form method="POST" id="medicationForm">
                <input type="hidden" name="action" id="formAction" value="add">
                <input type="hidden" name="id" id="formId">
                
                <div class="time-input-row">
                    <div class="form-group">
                        <label><i class="fas fa-clock"></i> Hour (0-23)</label>
                        <input type="number" name="hour_input" id="hourInput" placeholder="0-23" min="0" max="23" required>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-clock"></i> Minute (0-59)</label>
                        <input type="number" name="minute_input" id="minuteInput" placeholder="0-59" min="0" max="59" required>
                    </div>
                </div>
                
                <div class="form-group">
                    <label><i class="fas fa-pills"></i> Medication Name</label>
                    <input type="text" name="medication_name" id="medicationName" placeholder="e.g., Paracetamol" required>
                </div>
                
                <div class="form-group">
                    <label><i class="fas fa-flask"></i> Dosage</label>
                    <input type="text" name="dosage" id="dosage" placeholder="e.g., 500mg, 1 pill" required>
                </div>

                <div class="form-group">
                    <label><i class="fas fa-user"></i> Person Name</label>
                    <input type="text" name="person_name" id="personName" placeholder="Patient name" value="Unknown">
                </div>
                
                <div class="form-group">
                    <label><i class="fas fa-sticky-note"></i> Notes</label>
                    <textarea name="notes" id="notes" placeholder="Additional instructions..." rows="3"></textarea>
                </div>
                
                <div class="modal-buttons">
                    <button type="submit" class="btn-confirm">
                        <i class="fas fa-check"></i> Save
                    </button>
                    <button type="button" class="btn-cancel" onclick="closeModal()">
                        <i class="fas fa-times"></i> Cancel
                    </button>
                </div>
            </form>
        </div>
    </div>

    <div id="deleteModal" class="modal">
        <div class="modal-content">
            <h3><i class="fas fa-exclamation-triangle"></i> Confirm Deletion</h3>
            
            <div class="warning-icon">
                <i class="fas fa-exclamation-circle"></i>
            </div>
            
            <p style="text-align: center;">Are you sure you want to delete this medication?</p>
            
            <div class="med-details">
                <p><strong id="deleteMedName"></strong> at <strong id="deleteMedTime"></strong></p>
            </div>
            
            <form method="POST" id="deleteForm">
                <input type="hidden" name="action" value="delete">
                <input type="hidden" name="id" id="deleteId">
                
                <div class="modal-buttons">
                    <button type="submit" class="btn-delete-confirm">
                        <i class="fas fa-trash"></i> Yes, Delete
                    </button>
                    <button type="button" class="btn-cancel" onclick="closeDeleteModal()">
                        <i class="fas fa-times"></i> Cancel
                    </button>
                </div>
            </form>
        </div>
    </div>

    <div id="infoModal" class="modal">
        <div class="modal-content">
            <h3><i class="fas fa-info-circle"></i> Project Capsule Companion</h3>
            
            <div style="margin: 15px 0;">
                <p><i class="fas fa-capsules"></i> <strong>Medication Viewing System V1.0.0</strong></p>
                <p style="margin: 12px 0;">Built with Flask + OpenCV + Face Detection</p>
                <p>Real-time face eye detection</p>
                <p>Fully responsive mobile design</p>
                
                <h4 style="margin: 15px 0 8px 0; color: var(--primary);">Development Team</h4>
                <ul class="developer-list">
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Angeline lallabban</span> Lead Developer</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Ashley-kate Gelacio</span> Member</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Giselle Juan</span> Member</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Jmae Madayag</span> Member</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">John Lloyd Aguinaldo Miguel</span> Member</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Micho Milandres</span> Member</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Shantel Ramiscal Urmeneta</span> Member</li>
                    <li><i class="fas fa-user-circle"></i> <span class="dev-name">Xyla Casayuran Lagundimao</span> Member</li>
                </ul>
                
                <p><i class="fas fa-crown"></i> <strong>Version:</strong> 1.0.0</p>
                <p><i class="fas fa-calendar-alt"></i> <strong>Release Date:</strong> February 2025</p>
            </div>
            
            <div class="modal-buttons">
                <button class="btn-cancel" onclick="closeInfo()">
                    <i class="fas fa-times"></i> Close
                </button>
            </div>
        </div>
    </div>

    <div id="toast" class="toast">
        <i class="fas fa-check-circle"></i>
        <span id="toastMessage">Success!</span>
    </div>

    <script>
        function updateDateTime() {
            const now = new Date();
            document.getElementById('currentTime').textContent = 
                now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
            document.getElementById('currentDate').textContent = 
                now.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
        }
        updateDateTime();
        setInterval(updateDateTime, 1000);

        function updateTodayLogs() {
            fetch('/api/logs/stats')
                .then(response => response.json())
                .then(stats => {
                    document.getElementById('todayLogs').textContent = stats.today_logs || 0;
                })
                .catch(() => {});
        }
        updateTodayLogs();
        setInterval(updateTodayLogs, 30000);

        function openModal(mode, id='', hour='', minute='', name='', dosage='', person='', notes='') {
            document.getElementById('medicationModal').style.display = 'block';
            document.body.style.overflow = 'hidden';
            
            if (mode === 'add') {
                document.getElementById('modalTitle').innerHTML = '<i class="fas fa-plus"></i> Add Medication';
                document.getElementById('formAction').value = 'add';
                document.getElementById('formId').value = '';
                document.getElementById('hourInput').value = '';
                document.getElementById('minuteInput').value = '';
                document.getElementById('medicationName').value = '';
                document.getElementById('dosage').value = '';
                document.getElementById('personName').value = 'Unknown';
                document.getElementById('notes').value = '';
            } else {
                document.getElementById('modalTitle').innerHTML = '<i class="fas fa-edit"></i> Update Medication';
                document.getElementById('formAction').value = 'update';
                document.getElementById('formId').value = id;
                document.getElementById('hourInput').value = hour;
                document.getElementById('minuteInput').value = minute;
                document.getElementById('medicationName').value = name;
                document.getElementById('dosage').value = dosage;
                document.getElementById('personName').value = person;
                document.getElementById('notes').value = notes;
            }
        }

        function closeModal() {
            document.getElementById('medicationModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        function openDeleteModal(id, name, time) {
            document.getElementById('deleteModal').style.display = 'block';
            document.body.style.overflow = 'hidden';
            document.getElementById('deleteId').value = id;
            document.getElementById('deleteMedName').textContent = name;
            document.getElementById('deleteMedTime').textContent = time;
        }

        function closeDeleteModal() {
            document.getElementById('deleteModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        function showInfo() {
            document.getElementById('infoModal').style.display = 'block';
            document.body.style.overflow = 'hidden';
        }

        function closeInfo() {
            document.getElementById('infoModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        function showToast(message, type = 'success') {
            const toast = document.getElementById('toast');
            const toastMessage = document.getElementById('toastMessage');
            
            toast.className = 'toast ' + type;
            toastMessage.textContent = message;
            toast.classList.add('show');
            
            setTimeout(() => {
                toast.classList.remove('show');
            }, 3000);
        }

        window.onclick = function(event) {
            const medModal = document.getElementById('medicationModal');
            const deleteModal = document.getElementById('deleteModal');
            const infoModal = document.getElementById('infoModal');
            
            if (event.target === medModal) closeModal();
            if (event.target === deleteModal) closeDeleteModal();
            if (event.target === infoModal) closeInfo();
        }

        document.addEventListener('keydown', function(event) {
            if (event.key === 'Escape') {
                closeModal();
                closeDeleteModal();
                closeInfo();
            }
        });

        const videoFeed = document.getElementById('videoFeed');
        const patientStatusEl = document.getElementById('patientStatus');
        
        function updatePatientStatus() {
            const detected = Math.random() > 0.3;
            if (detected) {
                patientStatusEl.className = 'patient-status detected';
                patientStatusEl.innerHTML = '<i class="fas fa-user-check"></i><span>Patient Detected</span>';
            } else {
                patientStatusEl.className = 'patient-status not-detected';
                patientStatusEl.innerHTML = '<i class="fas fa-user-slash"></i><span>No Patient</span>';
            }
        }
        
        setInterval(updatePatientStatus, 2000);

        videoFeed.onerror = function() {
            setTimeout(() => {
                videoFeed.src = '/video?' + new Date().getTime();
            }, 1000);
        };

        document.getElementById('medicationForm').addEventListener('submit', function(e) {
            const hour = parseInt(document.getElementById('hourInput').value);
            const minute = parseInt(document.getElementById('minuteInput').value);
            
            if (hour < 0 || hour > 23 || minute < 0 || minute > 59) {
                e.preventDefault();
                showToast('Please enter valid time (0-23 hours, 0-59 minutes)', 'error');
                return false;
            }
            return true;
        });

        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get('deleted') === 'true') {
            showToast('Medication deleted successfully!', 'success');
            window.history.replaceState({}, document.title, window.location.pathname);
        } else if (urlParams.get('added') === 'true') {
            showToast('Medication added successfully!', 'success');
            window.history.replaceState({}, document.title, window.location.pathname);
        } else if (urlParams.get('updated') === 'true') {
            showToast('Medication updated successfully!', 'success');
            window.history.replaceState({}, document.title, window.location.pathname);
        }
    </script>
</body>
</html>
'''

LOGS_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Medication Logs - Viewing System</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <style>
        :root {
            --primary: #3b82f6;
            --primary-dark: #2563eb;
            --secondary: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --dark: #1f2937;
            --gray: #6b7280;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

        .header {
            background: white;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }

        .header h1 {
            color: var(--primary);
            font-size: 24px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .header .stats {
            display: flex;
            gap: 20px;
            margin-top: 15px;
            flex-wrap: wrap;
        }

        .stat-badge {
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            padding: 10px 20px;
            border-radius: 10px;
            font-size: 14px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .nav-bar {
            background: white;
            border-radius: 10px;
            padding: 10px;
            margin-bottom: 20px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }

        .nav-btn {
            padding: 10px 20px;
            border: none;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            text-decoration: none;
            transition: all 0.2s;
        }

        .nav-btn.primary {
            background: var(--primary);
            color: white;
        }

        .nav-btn.primary:hover {
            background: var(--primary-dark);
        }

        .nav-btn.secondary {
            background: var(--secondary);
            color: white;
        }

        .nav-btn.warning {
            background: var(--warning);
            color: white;
        }

        .filter-section {
            background: white;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
        }

        .filter-section h3 {
            margin-bottom: 15px;
            color: var(--dark);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .filter-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 15px;
        }

        .filter-group {
            display: flex;
            flex-direction: column;
            gap: 5px;
        }

        .filter-group label {
            font-size: 12px;
            font-weight: 600;
            color: var(--gray);
            text-transform: uppercase;
        }

        .filter-group input,
        .filter-group select {
            padding: 10px;
            border: 2px solid #e5e7eb;
            border-radius: 8px;
            font-size: 14px;
        }

        .filter-group input:focus,
        .filter-group select:focus {
            outline: none;
            border-color: var(--primary);
        }

        .filter-actions {
            display: flex;
            gap: 10px;
            justify-content: flex-end;
        }

        .filter-actions button {
            padding: 10px 20px;
            border: none;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }

        .btn-apply {
            background: var(--primary);
            color: white;
        }

        .btn-reset {
            background: var(--gray);
            color: white;
        }

        .logs-section {
            background: white;
            border-radius: 15px;
            padding: 20px;
            overflow-x: auto;
        }

        .table-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }

        .table-header h3 {
            color: var(--dark);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .export-btn {
            background: var(--secondary);
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            text-decoration: none;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            min-width: 1000px;
        }

        th {
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            font-weight: 600;
            font-size: 13px;
            text-transform: uppercase;
            padding: 15px 10px;
            text-align: left;
        }

        td {
            padding: 12px 10px;
            border-bottom: 1px solid #e5e7eb;
            font-size: 14px;
        }

        tr:hover td {
            background: #f3f4f6;
        }

        .status-badge {
            padding: 4px 8px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            display: inline-block;
        }

        .status-sent {
            background: #d1fae5;
            color: #065f46;
        }

        .pagination {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            margin-top: 20px;
            padding: 20px;
        }

        .pagination a,
        .pagination span {
            padding: 8px 16px;
            border-radius: 8px;
            text-decoration: none;
            color: var(--dark);
            background: white;
            border: 1px solid #e5e7eb;
        }

        .pagination a:hover {
            background: var(--primary);
            color: white;
            border-color: var(--primary);
        }

        .pagination .current {
            background: var(--primary);
            color: white;
            border-color: var(--primary);
        }

        .empty-state {
            text-align: center;
            padding: 40px;
            color: var(--gray);
        }

        .empty-state i {
            font-size: 48px;
            margin-bottom: 16px;
        }

        @media (max-width: 768px) {
            .filter-grid {
                grid-template-columns: 1fr;
            }
            
            .filter-actions {
                flex-direction: column;
            }
            
            .filter-actions button {
                width: 100%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>
                <i class="fas fa-history"></i>
                Medication Administration Logs
            </h1>
            <div class="stats">
                <div class="stat-badge">
                    <i class="fas fa-pills"></i>
                    Total Logs: {{ stats.total_logs }}
                </div>
                <div class="stat-badge">
                    <i class="fas fa-calendar-day"></i>
                    Today: {{ stats.today_logs }}
                </div>
                <div class="stat-badge">
                    <i class="fas fa-chart-line"></i>
                    Page {{ page }} of {{ total_pages }}
                </div>
            </div>
        </div>

        <div class="nav-bar">
            <a href="/" class="nav-btn primary">
                <i class="fas fa-home"></i> Dashboard
            </a>
            <a href="/logs" class="nav-btn secondary">
                <i class="fas fa-sync-alt"></i> Refresh
            </a>
            <a href="/api/logs/export" class="nav-btn warning">
                <i class="fas fa-download"></i> Export CSV
            </a>
        </div>

        <div class="filter-section">
            <h3><i class="fas fa-filter"></i> Filter Logs</h3>
            <form method="GET" action="/logs">
                <div class="filter-grid">
                    <div class="filter-group">
                        <label>Start Date</label>
                        <input type="datetime-local" name="start_date" value="{{ start_date }}">
                    </div>
                    <div class="filter-group">
                        <label>End Date</label>
                        <input type="datetime-local" name="end_date" value="{{ end_date }}">
                    </div>
                    <div class="filter-group">
                        <label>Medication</label>
                        <input type="text" name="medication" placeholder="Search medication..." value="{{ medication_filter }}">
                    </div>
                    <div class="filter-group">
                        <label>Person</label>
                        <input type="text" name="person" placeholder="Search person..." value="{{ person_filter }}">
                    </div>
                </div>
                <div class="filter-actions">
                    <button type="submit" class="btn-apply">
                        <i class="fas fa-search"></i> Apply Filters
                    </button>
                    <button type="button" class="btn-reset" onclick="resetFilters()">
                        <i class="fas fa-undo"></i> Reset
                    </button>
                </div>
            </form>
        </div>

        <div class="logs-section">
            <div class="table-header">
                <h3><i class="fas fa-list"></i> Recent Logs ({{ total_logs }} total)</h3>
                <a href="/api/logs/export" class="export-btn">
                    <i class="fas fa-file-csv"></i> Export All
                </a>
            </div>

            {% if logs %}
            <table>
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Medication</th>
                        <th>Person</th>
                        <th>Dosage</th>
                        <th>Count</th>
                        <th>Status</th>
                        <th>Sent By</th>
                        <th>Notes</th>
                    </tr>
                </thead>
                <tbody>
                    {% for log in logs %}
                    <tr>
                        <td>{{ log.sent_time }}</td>
                        <td><strong>{{ log.medication_name }}</strong></td>
                        <td>{{ log.person_name if log.person_name else 'Unknown' }}</td>
                        <td>{{ log.dosage }}</td>
                        <td>{{ log.medecine_count if log.medecine_count else 1 }}</td>
                        <td>
                            <span class="status-badge status-sent">
                                <i class="fas fa-check-circle"></i> {{ log.status }}
                            </span>
                        </td>
                        <td>{{ log.sent_by if log.sent_by else 'system' }}</td>
                        <td>{{ log.notes if log.notes else '-' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>

            {% if total_pages > 1 %}
            <div class="pagination">
                {% if page > 1 %}
                <a href="{{ url_for('view_logs', page=page-1, start_date=start_date, end_date=end_date, medication=medication_filter, person=person_filter) }}">
                    <i class="fas fa-chevron-left"></i> Previous
                </a>
                {% endif %}

                {% for p in range(1, total_pages + 1) %}
                    {% if p == page %}
                    <span class="current">{{ p }}</span>
                    {% elif p >= page-2 and p <= page+2 %}
                    <a href="{{ url_for('view_logs', page=p, start_date=start_date, end_date=end_date, medication=medication_filter, person=person_filter) }}">{{ p }}</a>
                    {% endif %}
                {% endfor %}

                {% if page < total_pages %}
                <a href="{{ url_for('view_logs', page=page+1, start_date=start_date, end_date=end_date, medication=medication_filter, person=person_filter) }}">
                    Next <i class="fas fa-chevron-right"></i>
                </a>
                {% endif %}
            </div>
            {% endif %}

            {% else %}
            <div class="empty-state">
                <i class="fas fa-inbox"></i>
                <h3>No logs found</h3>
                <p>No medication logs match your criteria.</p>
            </div>
            {% endif %}
        </div>
    </div>

    <script>
        function resetFilters() {
            document.querySelectorAll('.filter-group input').forEach(input => {
                input.value = '';
            });
            window.location.href = '/logs';
        }
    </script>
</body>
</html>
'''

import sys
import threading
import time
import socket
import requests
import json
from datetime import datetime
import csv
from io import StringIO

# Flask imports
from flask import Flask, Response, request, render_template_string, g, redirect, url_for, jsonify
import cv2
import sqlite3
import numpy as np

# PyQt6 imports
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QTextEdit, 
                             QGroupBox, QMessageBox, QSystemTrayIcon, QMenu,
                             QLineEdit, QComboBox, QSpinBox, QCheckBox, QGridLayout)
from PyQt6.QtCore import QThread, pyqtSignal, Qt, QTimer
from PyQt6.QtGui import QIcon, QTextCursor

# Custom imports
from libs.NGROK_Server import NgrokThread
from libs.QRCodeWidget import QRCodeWindow
from libs.SerialConnect import COMPortScanner, SerialComm
from libs.MedChecker    import MedCheck
from libs import Gvar
from libs.Database import (
    fetch_times, 
    log_medication_sent, 
    delete_time, 
    add_time, 
    update_time, 
    get_recent_logs, 
    get_logs_by_date_range,
    get_statistics,
    get_all_medications
)


# ==================== FLASK APPLICATION ====================

Gvar.app = Flask(__name__)
Gvar.app.secret_key = 'medication_system_secret_key_2025'

# Webcam setup with better error handling
cap = None
cap_lock = threading.Lock()
last_frame_time = 0
frame_timeout = 2.0  # seconds
camera_available = True
camera_error_count = 0
max_camera_errors = 5

# Data sending tracking
last_sent_times = {}  # Track last sent time for each medication
sent_log = []  # Log of sent data

def init_camera():
    """Initialize camera with better error handling"""
    global cap, camera_available, camera_error_count
    
    with cap_lock:
        try:
            if cap is None or not cap.isOpened():
                # Try multiple camera indices
                for i in range(3):
                    cap = cv2.VideoCapture(i)
                    if cap.isOpened():
                        # Set lower resolution for better performance
                        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                        camera_available = True
                        camera_error_count = 0
                        print(f"Camera initialized on index {i}")
                        break
                
                if cap is None or not cap.isOpened():
                    camera_available = False
                    print("No camera available")
                    return None
                    
            return cap
            
        except Exception as e:
            camera_available = False
            camera_error_count += 1
            print(f"Camera initialization error: {e}")
            return None

def release_camera():
    """Safely release camera"""
    global cap
    with cap_lock:
        if cap is not None:
            try:
                cap.release()
            except:
                pass
            cap = None

# Load face detection classifiers
try:
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
except Exception as e:
    print(f"Error loading face detection models: {e}")
    face_cascade = None
    smile_cascade = None
    eye_cascade = None


def send_to_com_port(data):
    """Send data to COM port if configured"""
    # This function will be implemented with PySerial
    print(f"📡 Would send to COM port: {json.dumps(data)}")

# ---------- Enhanced Webcam generator with face detection ----------
def generate_frames():
    """Generate video frames with face detection"""
    global last_frame_time, camera_available, camera_error_count
    cap = init_camera()
    frame_count = 0
    fps_start_time = datetime.now()
    fps = 0
    Gvar.patient_detected = False
    error_frame = None
    
    # Create error frame once
    error_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    cv2.putText(error_frame, "Camera Not Available", (150, 240), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.putText(error_frame, "Please check camera connection", (120, 280), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)
    
    while True:
        try:
            # Check if we need to reinitialize camera
            if camera_error_count >= max_camera_errors:
                camera_available = False
            
            current_time = time.time()
            if current_time - last_frame_time > frame_timeout:
                if not camera_available:
                    # Try to reinitialize camera
                    with cap_lock:
                        if cap is not None:
                            cap.release()
                            cap = None
                    cap = init_camera()
                    if camera_available:
                        camera_error_count = 0
            
            if not camera_available or cap is None:
                # Send error frame
                _, buffer = cv2.imencode('.jpg', error_frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
                frame_bytes = buffer.tobytes()
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                time.sleep(0.1)
                continue
            
            with cap_lock:
                if cap is not None and cap.isOpened():
                    ret, frame = cap.read()
                else:
                    ret = False
                    frame = None
            
            if not ret or frame is None:
                camera_error_count += 1
                if camera_error_count >= max_camera_errors:
                    camera_available = False
                continue
            
            last_frame_time = current_time
            camera_error_count = 0  # Reset error count on successful frame
            
            # Calculate FPS
            frame_count += 1
            if frame_count % 30 == 0:
                fps_end_time = datetime.now()
                time_diff = (fps_end_time - fps_start_time).total_seconds()
                fps = 30 / time_diff if time_diff > 0 else 0
                fps_start_time = fps_end_time
            
            # Resize frame for better performance
            frame = cv2.resize(frame, (640, 480))
            
            # Face detection
            if face_cascade is not None:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.1, 4, minSize=(100, 100))
                Gvar.patient_detected = len(faces) > 0
                
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    cv2.putText(frame, 'Patient', (x, y-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                    
                    if eye_cascade is not None:
                        roi_gray = gray[y:y+h, x:x+w]
                        roi_color = frame[y:y+h, x:x+w]
                        
                        eyes = eye_cascade.detectMultiScale(roi_gray)
                        for (ex, ey, ew, eh) in eyes:
                            cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 1)
                        
                        if smile_cascade is not None:
                            smiles = smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
                            for (sx, sy, sw, sh) in smiles:
                                cv2.rectangle(roi_color, (sx, sy), (sx+sw, sy+sh), (0, 0, 255), 1)
            
            # Add overlay information
            now = datetime.now()
            current_time_str = now.strftime("%H:%M:%S")
            
            cv2.putText(frame, 'Project Capsule', (10, 25), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            cv2.putText(frame, f'Time: {current_time_str}', (10, 45), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
            cv2.putText(frame, f'Patient: {"YES" if Gvar.patient_detected else "NO"}', (10, 65), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0) if Gvar.patient_detected else (0, 0, 255), 1)
            
            # Check for medication reminders
            with Gvar.app.app_context():
                times = fetch_times()
                y_pos = 90
                for t in times:
                    if t["hour"] == now.hour and t["minute"] == now.minute:
                        person_name = t["person_name"] if "person_name" in t.keys() else "Unknown"
                        reminder_text = f"REMINDER: {t['medication_name']} - {t['dosage']} - {person_name}"
                        cv2.putText(frame, reminder_text, (10, y_pos), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
                        y_pos += 20
                        if y_pos > 450:
                            break
            
            # Encode frame
            _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
            frame_bytes = buffer.tobytes()
            
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                   
        except Exception as e:
            print(f"Error in generate_frames: {e}")
            camera_error_count += 1
            time.sleep(0.1)
            continue

# ---------- Flask routes ----------
@Gvar.app.route('/', methods=['GET', 'POST'])
def index():
    """Main page"""
    times = fetch_times()
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'delete':
            id_val = request.form.get('id')
            if id_val:
                try:
                    delete_time(int(id_val))
                    return redirect(url_for('index', deleted='true'))
                except Exception as e:
                    return redirect(url_for('index', error=f"delete_error:{str(e)}"))
        
        try:
            hour = int(request.form.get('hour_input', -1))
            minute = int(request.form.get('minute_input', -1))
            medication_name = request.form.get('medication_name', '').strip()
            dosage = request.form.get('dosage', '').strip()
            person_name = request.form.get('person_name', '').strip()
            notes = request.form.get('notes', '').strip()
        except ValueError as e:
            return redirect(url_for('index', error=f"invalid_number:{str(e)}"))

        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            return redirect(url_for('index', error='invalid_time'))

        if not medication_name:
            return redirect(url_for('index', error='empty_name'))

        if not person_name:
            person_name = "Unknown"

        id_val = request.form.get('id')

        try:
            if action == 'add':
                add_time(hour, minute, medication_name, dosage, person_name, notes)
                return redirect(url_for('index', added='true'))
            elif action == 'update' and id_val:
                update_time(int(id_val), hour, minute, medication_name, dosage, person_name, notes)
                return redirect(url_for('index', updated='true'))
        except sqlite3.IntegrityError:
            return redirect(url_for('index', error='duplicate'))
        except Exception as e:
            return redirect(url_for('index', error=f"db_error:{str(e)}"))

        return redirect(url_for('index'))

    # Get logs for display
    logs = get_recent_logs(20) if 'show_logs' in request.args else []
    stats = get_statistics()
    
    return render_template_string(HTML_TEMPLATE, times=times, logs=logs, stats=stats)

@Gvar.app.route('/video')
def video():
    """Video feed route"""
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@Gvar.app.route('/api/medications', methods=['GET'])
def api_get_medications():
    """API endpoint to get all medications"""
    times = fetch_times()
    return jsonify([dict(t) for t in times])

@Gvar.app.route('/api/medications', methods=['POST'])
def api_add_medication():
    """API endpoint to add medication"""
    data = request.get_json()
    try:
        id = add_time(
            int(data['hour']),
            int(data['minute']),
            data['medication_name'],
            data.get('dosage', ''),
            data.get('person_name', 'Unknown'),
            data.get('notes', '')
        )
        return jsonify({'success': True, 'id': id})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@Gvar.app.route('/api/logs', methods=['GET'])
def api_get_logs():
    """API endpoint to get sent logs"""
    logs = get_recent_logs(100)
    return jsonify([dict(log) for log in logs])

@Gvar.app.route('/api/status', methods=['GET'])
def api_status():
    """API endpoint to get system status"""
    return jsonify({
        'camera_available': camera_available,
        'camera_error_count': camera_error_count,
        'total_medications': len(fetch_times()),
        'total_logs': len(sent_log),
        'last_sent': list(last_sent_times.keys()) if last_sent_times else []
    })

# Log viewing routes
@Gvar.app.route('/logs')
def view_logs():
    """Display medication logs page"""
    page = request.args.get('page', 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page
    
    # Get filter parameters
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    medication = request.args.get('medication', '')
    person = request.args.get('person', '')
    
    # Get logs with filters
    if start_date and end_date:
        logs = get_logs_by_date_range(start_date, end_date)
    else:
        logs = get_recent_logs(1000)  # Get more logs for filtering
    
    # Apply additional filters
    if medication:
        logs = [log for log in logs if medication.lower() in log['medication_name'].lower()]
    if person:
        logs = [log for log in logs if person.lower() in log.get('person_name', '').lower()]
    
    # Get statistics
    stats = get_statistics()
    
    # Paginate
    total_logs = len(logs)
    total_pages = (total_logs + per_page - 1) // per_page
    paginated_logs = logs[offset:offset + per_page]
    
    # Get all medications for filter dropdown
    medications = get_all_medications()
    
    return render_template_string(LOGS_TEMPLATE, 
                                logs=paginated_logs,
                                stats=stats,
                                page=page,
                                total_pages=total_pages,
                                total_logs=total_logs,
                                medications=medications,
                                start_date=start_date,
                                end_date=end_date,
                                medication_filter=medication,
                                person_filter=person)

@Gvar.app.route('/api/logs/export')
def export_logs():
    """Export logs as CSV"""
    try:
        # Get logs
        logs = get_recent_logs(10000)  # Get up to 10000 logs
        
        # Create CSV in memory
        si = StringIO()
        cw = csv.writer(si)
        
        # Write header
        cw.writerow(['ID', 'Time', 'Medication', 'Person', 'Dosage', 'Count', 'Status', 'Sent By', 'Notes'])
        
        # Write data
        for log in logs:
            cw.writerow([
                log['id'],
                log['sent_time'],
                log['medication_name'],
                log.get('person_name', ''),
                log['dosage'],
                log.get('medecine_count', 1),
                log['status'],
                log.get('sent_by', 'system'),
                log.get('notes', '')
            ])
        
        # Create response
        output = si.getvalue()
        response = Response(output, mimetype='text/csv')
        response.headers['Content-Disposition'] = f'attachment; filename=medication_logs_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        return response
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@Gvar.app.route('/api/logs/stats')
def api_log_stats():
    """API endpoint for log statistics"""
    return jsonify(get_statistics())

# HTML Templates


# ==================== PYQT6 GUI CONTROLLER ====================

class FlaskServerThread(QThread):
    """Thread to run Flask server"""
    log_signal = pyqtSignal(str)
    
    def __init__(self, host='0.0.0.0', port=5000, debug=False):
        super().__init__()
        self.host = host
        self.port = port
        self.debug = debug
        self.is_running = True
        
    def run(self):
        """Run Flask server"""
        try:
            self.log_signal.emit(f"🚀 Starting Flask server...")
            self.log_signal.emit(f"📡 Local URL: http://localhost:{self.port}")
            
            # Get local IP
            local_ip = self.get_local_ip()
            if local_ip:
                self.log_signal.emit(f"🌐 Network URL: http://{local_ip}:{self.port}")
            
            # Suppress Flask logging
            import logging
            log = logging.getLogger('werkzeug')
            log.setLevel(logging.ERROR)
            
            # Start Flask
            Gvar.app.run(
                host=self.host, 
                port=self.port, 
                debug=self.debug,
                threaded=True,
                use_reloader=False
            )
            
        except OSError as e:
            if "Address already in use" in str(e):
                self.log_signal.emit(f"❌ Port {self.port} is already in use!")
                self.log_signal.emit(f"💡 Try a different port or close the other application")
            else:
                self.log_signal.emit(f"❌ Flask server error: {str(e)}")
        except Exception as e:
            self.log_signal.emit(f"❌ Flask server error: {str(e)}")
    
    def get_local_ip(self):
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return None
    
    def stop(self):
        """Stop Flask server"""
        self.is_running = False
        self.log_signal.emit("🛑 Stopping Flask server...")
        self.terminate()

class MainWindow(QMainWindow):
    """Main GUI Window"""
    
    def __init__(self):
        super().__init__()
        self.flask_thread = None
        self.ngrok_thread = None
        self.com_scanner = None
        self.serial_comm = None  # Add serial communication object
        self.current_public_url = None
        self.sent_data_log = []

        self.com_scanner = COMPortScanner()
        self.serial_comm = SerialComm()  # Initialize serial communication
        
        # Connect serial signals
        self.serial_comm.connected_signal.connect(self.on_serial_connected)
        self.serial_comm.disconnected_signal.connect(self.on_serial_disconnected)
        self.serial_comm.rx_signal.connect(self.on_serial_data_received)
        self.serial_comm.error_signal.connect(self.on_serial_error)

        self.med_check = MedCheck()
        # Connect signals
        self.med_check.message.connect(self.log_message)
        self.med_check.serial_command.connect(self.send_command_auto)
        # Start the thread
        self.med_check.start()


        self.init_ui()
        self.setup_tray_icon()

        QTimer().singleShot(5000, self.open_browser)
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Project Capsule v1.0.0")
        self.setGeometry(100, 100, 900, 700)
        
        self.setStyleSheet("""
            QMainWindow { background-color: #2b2b2b; }
            QGroupBox { color: #ffffff; border: 2px solid #555; border-radius: 5px; margin-top: 10px; font-weight: bold; }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px 0 5px; }
            QLabel { color: #ffffff; }
            QPushButton { background-color: #4CAF50; color: white; border: none; padding: 8px 16px; border-radius: 4px; font-weight: bold; }
            QPushButton:hover { background-color: #45a049; }
            QPushButton:disabled { background-color: #cccccc; }
            QPushButton#stopButton { background-color: #f44336; }
            QPushButton#stopButton:hover { background-color: #da190b; }
            QPushButton#scanButton { background-color: #2196F3; }
            QPushButton#scanButton:hover { background-color: #0b7dda; }
            QPushButton#connectButton { background-color: #FF9800; }
            QPushButton#connectButton:hover { background-color: #F57C00; }
            QTextEdit { background-color: #1e1e1e; color: #00ff00; font-family: 'Courier New', monospace; border: 1px solid #555; border-radius: 4px; }
            QLineEdit, QComboBox, QSpinBox { background-color: #3c3c3c; color: white; border: 1px solid #555; border-radius: 3px; padding: 5px; }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        title = QLabel("🏥 Project Capsule Control v1.0.0")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #4CAF50; padding: 10px; background-color: #1e1e1e; border-radius: 5px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)
        
        top_layout = QHBoxLayout()
        
        server_group = QGroupBox("⚙️ Server Configuration")
        server_layout = QVBoxLayout()
        
        host_layout = QHBoxLayout()
        host_layout.addWidget(QLabel("Host:"))
        self.host_combo = QComboBox()
        self.host_combo.addItems(['0.0.0.0', '127.0.0.1', 'localhost'])
        self.host_combo.setCurrentText('0.0.0.0')
        host_layout.addWidget(self.host_combo)
        
        host_layout.addWidget(QLabel("Port:"))
        self.port_spin = QSpinBox()
        self.port_spin.setRange(1024, 65535)
        self.port_spin.setValue(5000)
        host_layout.addWidget(self.port_spin)
        host_layout.addStretch()
        server_layout.addLayout(host_layout)
        
        self.debug_check = QCheckBox("Debug Mode")
        self.debug_check.setChecked(True)
        self.debug_check.setStyleSheet("color: white;")
        server_layout.addWidget(self.debug_check)
        
        server_group.setLayout(server_layout)
        top_layout.addWidget(server_group, 2)
        
        com_group = QGroupBox("🔌 COM Port Configuration")
        com_layout = QVBoxLayout()
        
        com_select_layout = QHBoxLayout()
        com_select_layout.addWidget(QLabel("Port:"))
        self.com_port_combo = QComboBox()
        self.com_port_combo.setEditable(True)
        self.com_port_combo.addItem("None")
        com_select_layout.addWidget(self.com_port_combo)
        
        self.scan_com_btn = QPushButton("Scan")
        self.scan_com_btn.setObjectName("scanButton")
        self.scan_com_btn.clicked.connect(self.scan_com_ports)
        com_select_layout.addWidget(self.scan_com_btn)
        
        self.connect_com_btn = QPushButton("Connect")
        self.connect_com_btn.setObjectName("connectButton")
        self.connect_com_btn.clicked.connect(self.connect_com_port)
        self.connect_com_btn.setEnabled(False)
        com_select_layout.addWidget(self.connect_com_btn)
        
        self.disconnect_com_btn = QPushButton("Disconnect")
        self.disconnect_com_btn.setObjectName("stopButton")
        self.disconnect_com_btn.clicked.connect(self.disconnect_com_port)
        self.disconnect_com_btn.setEnabled(False)
        com_select_layout.addWidget(self.disconnect_com_btn)
        
        com_layout.addLayout(com_select_layout)
        
        baud_layout = QHBoxLayout()
        baud_layout.addWidget(QLabel("Baud Rate:"))
        self.baud_combo = QComboBox()
        self.baud_combo.addItems(['9600', '19200', '38400', '57600', '115200'])
        self.baud_combo.setCurrentText('9600')
        baud_layout.addWidget(self.baud_combo)
        
        self.com_status_label = QLabel("Disconnected")
        self.com_status_label.setStyleSheet("color: #f44336;")
        baud_layout.addWidget(self.com_status_label)
        baud_layout.addStretch()
        com_layout.addLayout(baud_layout)

        command_layout = QHBoxLayout()
        self.manual_command = QLineEdit()
        self.manual_command.setPlaceholderText("Enter command to send")
        self.manual_command.returnPressed.connect(self.send_command)
        command_layout.addWidget(self.manual_command)

        self.send_command_btn = QPushButton("Send Command")
        self.send_command_btn.setEnabled(False)
        self.send_command_btn.clicked.connect(self.send_command)
        command_layout.addWidget(self.send_command_btn)
        com_layout.addLayout(command_layout)

        com_group.setLayout(com_layout)
        top_layout.addWidget(com_group, 1)
        
        main_layout.addLayout(top_layout)
        
        ngrok_group = QGroupBox("🌐 NGROK Configuration")
        ngrok_layout = QGridLayout()
        
        ngrok_layout.addWidget(QLabel("Authtoken:"), 0, 0)
        self.token_edit = QLineEdit()
        self.token_edit.setPlaceholderText("Enter NGROK authtoken (optional)")
        self.token_edit.setEchoMode(QLineEdit.EchoMode.Password)
        ngrok_layout.addWidget(self.token_edit, 0, 1)
        
        self.show_token_check = QCheckBox("Show")
        self.show_token_check.stateChanged.connect(self.toggle_token_visibility)
        ngrok_layout.addWidget(self.show_token_check, 0, 2)
        
        ngrok_layout.addWidget(QLabel("Region:"), 1, 0)
        self.region_combo = QComboBox()
        self.region_combo.addItems(['us', 'eu', 'ap', 'au', 'sa', 'jp', 'in'])
        ngrok_layout.addWidget(self.region_combo, 1, 1)
        
        ngrok_group.setLayout(ngrok_layout)
        main_layout.addWidget(ngrok_group)
        
        button_layout = QHBoxLayout()
        
        self.start_flask_btn = QPushButton("🚀 Start Flask Server")
        self.start_flask_btn.clicked.connect(self.start_flask)
        button_layout.addWidget(self.start_flask_btn)
        
        self.stop_flask_btn = QPushButton("🛑 Stop Flask Server")
        self.stop_flask_btn.setObjectName("stopButton")
        self.stop_flask_btn.clicked.connect(self.stop_flask)
        self.stop_flask_btn.setEnabled(False)
        button_layout.addWidget(self.stop_flask_btn)
        
        self.start_ngrok_btn = QPushButton("🌐 Start NGROK")
        self.start_ngrok_btn.clicked.connect(self.start_ngrok)
        self.start_ngrok_btn.setEnabled(False)
        button_layout.addWidget(self.start_ngrok_btn)
        
        self.stop_ngrok_btn = QPushButton("🛑 Stop NGROK")
        self.stop_ngrok_btn.setObjectName("stopButton")
        self.stop_ngrok_btn.clicked.connect(self.stop_ngrok)
        self.stop_ngrok_btn.setEnabled(False)
        button_layout.addWidget(self.stop_ngrok_btn)
        
        main_layout.addLayout(button_layout)
        
        url_group = QGroupBox("🔗 Server URLs")
        url_layout = QVBoxLayout()
        
        local_layout = QHBoxLayout()
        local_layout.addWidget(QLabel("Local:"))
        self.local_url_label = QLabel("http://localhost:5000")
        self.local_url_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.local_url_label.setStyleSheet("background-color: #3c3c3c; padding: 5px; border-radius: 3px;")
        local_layout.addWidget(self.local_url_label)
        url_layout.addLayout(local_layout)
        
        network_layout = QHBoxLayout()
        network_layout.addWidget(QLabel("Network:"))
        self.network_url_label = QLabel("Not available")
        self.network_url_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.network_url_label.setStyleSheet("background-color: #3c3c3c; padding: 5px; border-radius: 3px;")
        network_layout.addWidget(self.network_url_label)
        url_layout.addLayout(network_layout)
        
        public_layout = QHBoxLayout()
        public_layout.addWidget(QLabel("Public:"))
        self.public_url_label = QLabel("Not connected")
        self.public_url_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.public_url_label.setStyleSheet("background-color: #3c3c3c; padding: 5px; border-radius: 3px;")
        public_layout.addWidget(self.public_url_label)
        url_layout.addLayout(public_layout)
        
        qr_layout = QHBoxLayout()
        self.qr_btn = QPushButton("📱 Show QR Code")
        self.qr_btn.clicked.connect(self.show_qr_code)
        self.qr_btn.setEnabled(False)
        qr_layout.addWidget(self.qr_btn)
        
        self.copy_url_btn = QPushButton("📋 Copy Public URL")
        self.copy_url_btn.clicked.connect(self.copy_public_url)
        self.copy_url_btn.setEnabled(False)
        qr_layout.addWidget(self.copy_url_btn)
        
        self.open_browser_btn = QPushButton("🌐 Open Browser")
        self.open_browser_btn.clicked.connect(self.open_browser)
        self.open_browser_btn.setEnabled(False)
        qr_layout.addWidget(self.open_browser_btn)
        
        url_layout.addLayout(qr_layout)
        url_group.setLayout(url_layout)
        main_layout.addWidget(url_group)
        
        log_group = QGroupBox("📋 Sent Medication Data")
        log_layout = QVBoxLayout()
        
        self.sent_data_display = QTextEdit()
        self.sent_data_display.setReadOnly(True)
        self.sent_data_display.setMaximumHeight(150)
        log_layout.addWidget(self.sent_data_display)
        
        clear_sent_btn = QPushButton("🧹 Clear Sent Log")
        clear_sent_btn.clicked.connect(self.clear_sent_log)
        log_layout.addWidget(clear_sent_btn)
        
        log_group.setLayout(log_layout)
        main_layout.addWidget(log_group)
        
        system_group = QGroupBox("📋 System Logs")
        system_layout = QVBoxLayout()
        
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        system_layout.addWidget(self.log_output)
        
        clear_btn = QPushButton("🧹 Clear Log")
        clear_btn.clicked.connect(self.clear_log)
        system_layout.addWidget(clear_btn)
        
        system_group.setLayout(system_layout)
        main_layout.addWidget(system_group)
        
        # Add serial RX display
        rx_group = QGroupBox("📨 Serial Data Received")
        rx_layout = QVBoxLayout()
        
        self.rx_display = QTextEdit()
        self.rx_display.setReadOnly(True)
        self.rx_display.setMaximumHeight(100)
        rx_layout.addWidget(self.rx_display)
        
        clear_rx_btn = QPushButton("🧹 Clear RX")
        clear_rx_btn.clicked.connect(self.clear_rx_display)
        rx_layout.addWidget(clear_rx_btn)
        
        rx_group.setLayout(rx_layout)
        main_layout.addWidget(rx_group)
        
        self.status_label = QLabel("Ready")
        self.statusBar().addWidget(self.status_label)
        
        QTimer.singleShot(100, self.start_flask)
        QTimer.singleShot(500, self.scan_com_ports)
    
    def setup_tray_icon(self):
        """Setup system tray icon"""
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon.fromTheme("applications-system"))
        
        tray_menu = QMenu()
        show_action = tray_menu.addAction("Show Window")
        show_action.triggered.connect(self.show)
        hide_action = tray_menu.addAction("Hide Window")
        hide_action.triggered.connect(self.hide)
        tray_menu.addSeparator()
        
        start_action = tray_menu.addAction("Start Server")
        start_action.triggered.connect(self.start_flask)
        stop_action = tray_menu.addAction("Stop Server")
        stop_action.triggered.connect(self.stop_flask)
        tray_menu.addSeparator()
        
        quit_action = tray_menu.addAction("Quit")
        quit_action.triggered.connect(self.quit_app)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
    
    def toggle_token_visibility(self):
        """Toggle NGROK token visibility"""
        if self.show_token_check.isChecked():
            self.token_edit.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.token_edit.setEchoMode(QLineEdit.EchoMode.Password)
    
    def scan_com_ports(self):
        """Scan for available COM ports using PySerial"""
        self.log_message("🔍 Scanning for COM ports using PySerial...")
        self.scan_com_btn.setEnabled(False)
        self.com_port_combo.clear()
        self.com_port_combo.addItem("Scanning...")
        
        self.com_scanner.ports_found.connect(self.update_com_ports)
        self.com_scanner.finished.connect(lambda: self.scan_com_btn.setEnabled(True))
        self.com_scanner.start()

    def update_com_ports(self, ports):
        """Update COM port list"""
        self.com_port_combo.clear()
        self.com_port_combo.addItem("None")
        
        if ports:
            for port in ports:
                self.com_port_combo.addItem(port)
            self.log_message(f"✅ Found {len(ports)} COM ports")
            self.connect_com_btn.setEnabled(True)
        else:
            self.log_message("⚠️ No COM ports found")
            self.connect_com_btn.setEnabled(False)
    
    def connect_com_port(self):
        """Connect to selected COM port"""
        port = self.com_port_combo.currentText()
        if port == "None" or not port:
            QMessageBox.warning(self, "Warning", "Please select a COM port")
            return
        
        baud = int(self.baud_combo.currentText())
        
        self.log_message(f"🔌 Connecting to {port} at {baud} baud...")
        if self.serial_comm.open(port, baud):
            self.connect_com_btn.setEnabled(False)
            self.disconnect_com_btn.setEnabled(True)
            self.send_command_btn.setEnabled(True)
            self.com_status_label.setText(f"Connected to {port}")
            self.com_status_label.setStyleSheet("color: #4CAF50;")
        else:
            self.log_message(f"❌ Failed to connect to {port}")
    
    def disconnect_com_port(self):
        """Disconnect from COM port"""
        self.log_message("🔌 Disconnecting from COM port...")
        self.serial_comm.close()
        self.connect_com_btn.setEnabled(True)
        self.disconnect_com_btn.setEnabled(False)
        self.send_command_btn.setEnabled(False)
        self.com_status_label.setText("Disconnected")
        self.com_status_label.setStyleSheet("color: #f44336;")
    
    def on_serial_connected(self, port):
        """Handle serial connection"""
        self.log_message(f"✅ Connected to {port}")
    
    def on_serial_disconnected(self, port):
        """Handle serial disconnection"""
        self.log_message(f"🔌 Disconnected from {port}")
        self.disconnect_com_port()  # Ensure UI is updated
    
    def on_serial_data_received(self, data):
        """Handle received serial data"""
        timestamp = time.strftime("%H:%M:%S")
        self.rx_display.append(f"[{timestamp}] RX: {data}")
        self.log_message(f"📨 Received: {data}")
    
    def on_serial_error(self, error):
        """Handle serial error"""
        self.log_message(f"❌ Serial error: {error}")
    
    def send_command(self):
        """Send command to serial port"""
        command = self.manual_command.text().strip()
        if not command:
            return
        
        if self.serial_comm.send(command):
            self.log_message(f"📤 Sent: {command}")
            self.manual_command.clear()
        else:
            self.log_message("❌ Failed to send command")
    
    def send_command_auto(self, command):
        """Send command to serial port"""

        if self.serial_comm.send(command):
            self.log_message(f"📤 Sent: {command}")
            self.manual_command.clear()
        else:
            self.log_message("❌ Failed to send command")


    def clear_rx_display(self):
        """Clear received data display"""
        self.rx_display.clear()
        self.log_message("🧹 RX display cleared")
    
    def log_message(self, message):
        """Add message to log output"""
        timestamp = time.strftime("%H:%M:%S")
        formatted_msg = f"[{timestamp}] {message}"
        self.log_output.append(formatted_msg)
        
        cursor = self.log_output.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.log_output.setTextCursor(cursor)

    def on_medication_sent(self, med_data):
        """Handle medication sent event"""
        print(f"Medication sent to GUI: {med_data}")
        # Update your sent data display
        # self.add_sent_data_log(med_data)

    def add_sent_data_log(self, data):
        """Add sent data to display"""
        self.sent_data_log.append(data)
        if len(self.sent_data_log) > 50:
            self.sent_data_log = self.sent_data_log[-50:]
        
        self.update_sent_data_display()
    
    def update_sent_data_display(self):
        """Update sent data display"""
        self.sent_data_display.clear()
        for item in reversed(self.sent_data_log):
            self.sent_data_display.append(
                f"[{item.get('sent_at', '')}] {item.get('medication', '')} - {item.get('dosage', '')} - {item.get('person', 'Unknown')}"
            )
    
    def clear_sent_log(self):
        """Clear sent data log"""
        self.sent_data_log.clear()
        self.sent_data_display.clear()
        self.log_message("🧹 Sent data log cleared")
    
    def clear_log(self):
        """Clear system log output"""
        self.log_output.clear()
        self.log_message("📋 System log cleared")
    
    def get_local_ip(self):
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return None
    
    def start_flask(self):
        """Start Flask server"""
        host = self.host_combo.currentText()
        port = self.port_spin.value()
        debug = self.debug_check.isChecked()
        
        self.log_message("=" * 50)
        self.log_message(f"🚀 Initializing Flask server...")
        
        self.local_url_label.setText(f"http://localhost:{port}")
        
        local_ip = self.get_local_ip()
        if local_ip:
            network_url = f"http://{local_ip}:{port}"
            self.network_url_label.setText(network_url)
            self.log_message(f"🌐 Network URL: {network_url}")
        
        self.flask_thread = FlaskServerThread(host, port, debug)
        self.flask_thread.log_signal.connect(self.log_message)
        self.flask_thread.start()
        
        self.start_flask_btn.setEnabled(False)
        self.stop_flask_btn.setEnabled(True)
        self.start_ngrok_btn.setEnabled(True)
        self.open_browser_btn.setEnabled(True)
        
        self.status_label.setText(f"Flask running on port {port}")
    
    def stop_flask(self):
        """Stop Flask server"""
        if self.flask_thread and self.flask_thread.isRunning():
            self.log_message("🛑 Stopping Flask server...")
            self.flask_thread.stop()
            self.flask_thread = None
        
        self.stop_ngrok()
        
        self.start_flask_btn.setEnabled(True)
        self.stop_flask_btn.setEnabled(False)
        self.start_ngrok_btn.setEnabled(False)
        self.open_browser_btn.setEnabled(False)
        
        self.network_url_label.setText("Not available")
        self.public_url_label.setText("Not connected")
        self.qr_btn.setEnabled(False)
        self.copy_url_btn.setEnabled(False)
        
        self.status_label.setText("Flask stopped")
    
    def start_ngrok(self):
        """Start NGROK tunnel"""
        if not self.flask_thread or not self.flask_thread.isRunning():
            QMessageBox.warning(self, "Warning", "Please start Flask server first!")
            return
        
        port = self.port_spin.value()
        region = self.region_combo.currentText()
        authtoken = self.token_edit.text().strip() or None
        
        self.log_message("=" * 50)
        self.log_message(f"🌐 Initializing NGROK tunnel...")
        
        self.ngrok_thread = NgrokThread(port, region, authtoken)
        self.ngrok_thread.log_signal.connect(self.log_message)
        self.ngrok_thread.url_signal.connect(self.update_public_url)
        self.ngrok_thread.error_signal.connect(self.handle_ngrok_error)
        self.ngrok_thread.start()
        
        self.start_ngrok_btn.setEnabled(False)
        self.stop_ngrok_btn.setEnabled(True)
        self.status_label.setText("NGROK starting...")
    
    def handle_ngrok_error(self, error):
        """Handle NGROK errors"""
        if error == "NGROK_NOT_FOUND":
            QMessageBox.critical(self, "NGROK Not Found", 
                "NGROK executable not found!\n\nPlease install NGROK from:\nhttps://ngrok.com/download")
            self.start_ngrok_btn.setEnabled(True)
            self.stop_ngrok_btn.setEnabled(False)
        elif error == "NGROK_ALREADY_RUNNING":
            reply = QMessageBox.question(self, "NGROK Already Running",
                "NGROK appears to be already running.\n\nDo you want to try connecting anyway?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.try_connect_existing_ngrok()
    
    def try_connect_existing_ngrok(self):
        """Try to connect to existing NGROK instance"""
        try:
            response = requests.get('http://127.0.0.1:4040/api/tunnels', timeout=5)
            if response.status_code == 200:
                data = response.json()
                tunnels = data.get('tunnels', [])
                for tunnel in tunnels:
                    if tunnel.get('proto') == 'https':
                        public_url = tunnel.get('public_url')
                        self.update_public_url(public_url)
                        self.log_message(f"✅ Connected to existing NGROK tunnel")
                        break
        except:
            self.log_message("❌ Could not connect to existing NGROK")
            self.start_ngrok_btn.setEnabled(True)
            self.stop_ngrok_btn.setEnabled(False)
    
    def stop_ngrok(self):
        """Stop NGROK tunnel"""
        if self.ngrok_thread and self.ngrok_thread.isRunning():
            self.log_message("🛑 Stopping NGROK tunnel...")
            self.ngrok_thread.stop()
            self.ngrok_thread = None
        
        self.start_ngrok_btn.setEnabled(True)
        self.stop_ngrok_btn.setEnabled(False)
        self.public_url_label.setText("Not connected")
        self.qr_btn.setEnabled(False)
        self.copy_url_btn.setEnabled(False)
        self.current_public_url = None
        self.status_label.setText("NGROK stopped")
    
    def update_public_url(self, url):
        """Update public URL display"""
        self.public_url_label.setText(url)
        self.current_public_url = url
        self.qr_btn.setEnabled(True)
        self.copy_url_btn.setEnabled(True)
        self.log_message(f"✅ Public URL: {url}")
        self.status_label.setText("NGROK connected!")
        
        if self.tray_icon:
            self.tray_icon.showMessage("NGROK Connected", f"Public URL: {url}",
                QSystemTrayIcon.MessageIcon.Information, 3000)
    
    def show_qr_code(self):
        """Show QR code for public URL"""
        if self.current_public_url:
            self.qr_window = QRCodeWindow(self.current_public_url)
            self.qr_window.show()
    
    def copy_public_url(self):
        """Copy public URL to clipboard"""
        if self.current_public_url:
            clipboard = QApplication.clipboard()
            clipboard.setText(self.current_public_url)
            self.log_message("📋 Public URL copied to clipboard")
            self.status_label.setText("URL copied!")
            QTimer.singleShot(2000, lambda: self.status_label.setText("Ready"))
    
    def open_browser(self):
        """Open browser to local URL"""
        import webbrowser
        port = self.port_spin.value()
        webbrowser.open(f"http://localhost:{port}")
    
    def closeEvent(self, event):
        """Handle window close event"""
        event.ignore()
        self.hide()
        self.tray_icon.showMessage("Project Capsule",
            "Application minimized to system tray",
            QSystemTrayIcon.MessageIcon.Information, 2000)
        self.quit_app()
    
    def quit_app(self):
        """Quit application"""
        self.log_message("🛑 Shutting down...")
        self.stop_flask()
        self.stop_ngrok()
        self.disconnect_com_port()
        
        time.sleep(1)
        QApplication.quit()


# ==================== MAIN ENTRY POINT ====================

def main():
    """Main entry point"""
    # Start PyQt application
    qt_app = QApplication(sys.argv)
    qt_app.setApplicationName("Project Capsule")
    qt_app.setApplicationDisplayName("Project Capsule v1.0.0")
    
    window = MainWindow()
    window.show()
    
    sys.exit(qt_app.exec())

if __name__ == "__main__":
    main()