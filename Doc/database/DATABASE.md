# Database design

PostgreSQL. The full SQL is in `schema.sql`. In the running project the tables are created by
Django from each module's `models.py` and `migrations/`; do not run `schema.sql` by hand on the same database.

## Diagram
```mermaid
erDiagram
    Role ||--o{ User : "role_ref"
    User |o--o| Patient : "user"
    User ||--o| Doctor : "user"
    Department ||--o{ Doctor : "department"
    Patient ||--o{ Appointment : "patient"
    Doctor ||--o{ Appointment : "doctor"
    Appointment ||--o| Consultation : "appointment"
    Consultation ||--o{ LabRequest : "consultation"
    LabRequest ||--o| LabResult : "request"
    User ||--o{ LabResult : "recorded_by"
    Consultation ||--o{ Prescription : "consultation"
    Prescription ||--o{ PrescriptionItem : "prescription"
    Medicine ||--o{ PrescriptionItem : "medicine"
    Patient ||--o{ TriageAssessment : "patient"
    Department |o--o{ TriageAssessment : "department"
    User ||--o{ Notification : "user"
    User |o--o{ AuditLog : "user"
```

## Tables
### Role (`accounts_role`)
| Column | Type |
|---|---|
| `id` | Key |
| `name` | Char |

### User (`accounts_user`)
| Column | Type |
|---|---|
| `id` | Key |
| `password` | Char |
| `last_login` | DateTime |
| `email` | Char |
| `full_name` | Char |
| `role_id` | FK |
| `is_active` | Boolean |

### Patient (`patients_patient`)
| Column | Type |
|---|---|
| `id` | Key |
| `user_id` | FK |
| `full_name` | Char |
| `date_of_birth` | Date |
| `sex` | Char |
| `phone` | Char |
| `allergies` | Text (encrypted) |
| `medical_history` | Text (encrypted) |
| `created_at` | DateTime |

### Department (`appointments_department`)
| Column | Type |
|---|---|
| `id` | Key |
| `name` | Char |

### Doctor (`appointments_doctor`)
| Column | Type |
|---|---|
| `id` | Key |
| `user_id` | FK |
| `department_id` | FK |

### Appointment (`appointments_appointment`)
| Column | Type |
|---|---|
| `id` | Key |
| `patient_id` | FK |
| `doctor_id` | FK |
| `start` | DateTime |
| `status` | Char |
| `priority` | PositiveSmallInteger |
| `reason` | Text (encrypted) |
| `checked_in_at` | DateTime |
| `queue_number` | PositiveInteger |

### Consultation (`consultations_consultation`)
| Column | Type |
|---|---|
| `id` | Key |
| `appointment_id` | FK |
| `notes` | Text (encrypted) |
| `diagnosis` | Text (encrypted) |
| `created_at` | DateTime |

### LabRequest (`laboratory_labrequest`)
| Column | Type |
|---|---|
| `id` | Key |
| `consultation_id` | FK |
| `test_name` | Char |
| `status` | Char |
| `requested_at` | DateTime |

### LabResult (`laboratory_labresult`)
| Column | Type |
|---|---|
| `id` | Key |
| `request_id` | FK |
| `value` | Text (encrypted) |
| `recorded_by_id` | FK |
| `result_date` | DateTime |

### Medicine (`pharmacy_medicine`)
| Column | Type |
|---|---|
| `id` | Key |
| `name` | Char |
| `category` | Char |
| `stock` | PositiveInteger |
| `reorder_level` | PositiveInteger |
| `expiry_date` | Date |

### Prescription (`pharmacy_prescription`)
| Column | Type |
|---|---|
| `id` | Key |
| `consultation_id` | FK |
| `status` | Char |
| `created_at` | DateTime |

### PrescriptionItem (`pharmacy_prescriptionitem`)
| Column | Type |
|---|---|
| `id` | Key |
| `prescription_id` | FK |
| `medicine_id` | FK |
| `dosage` | Char |
| `quantity` | PositiveInteger |

### TriageAssessment (`triage_triageassessment`)
| Column | Type |
|---|---|
| `id` | Key |
| `patient_id` | FK |
| `symptoms` | Text (encrypted) |
| `urgency` | Char |
| `department_id` | FK |
| `reasons` | JSON |
| `confidence` | Float |
| `model_name` | Char |
| `created_at` | DateTime |

### Notification (`notifications_notification`)
| Column | Type |
|---|---|
| `id` | Key |
| `user_id` | FK |
| `message` | Char |
| `is_read` | Boolean |
| `created_at` | DateTime |

### AuditLog (`core_auditlog`)
| Column | Type |
|---|---|
| `id` | Key |
| `user_id` | FK |
| `action` | Char |
| `record_reference` | Char |
| `timestamp` | DateTime |
