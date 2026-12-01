# Database design

## User
| Field | Type | Constraints |
|---|---|---|
| id | Integer | Primary key |
| name | String(80) | Required |
| email | String(160) | Required, unique, indexed |
| password_hash | String(256) | Required |

## Transaction
| Field | Type | Constraints |
|---|---|---|
| id | Integer | Primary key |
| user_id | Integer | Foreign key to User.id, required, indexed |
| kind | String(10) | income or expense |
| amount | Numeric(10,2) | Required, positive |
| category | String(50) | Required |
| description | String(200) | Optional |
| occurred_on | Date | Required |
| created_at | DateTime | Required |

One User has many Transactions. Each Transaction belongs to one User. Deleting a user cascades to their transactions. Ownership-scoped queries protect transaction records.
