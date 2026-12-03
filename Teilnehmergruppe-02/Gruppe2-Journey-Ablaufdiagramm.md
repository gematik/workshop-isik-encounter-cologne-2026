```mermaid
flowchart TD
    A[Patientaufnahme] --> B[Vorbereitung und Aufklärung]
    B --> C[Angiographie]
    C --> D[Schockereignis]
    D --> E[Notfallmaßnahmen]
    E --> F[Entscheidung zur Intensivverlegung]
    F --> G[Transport zur Intensivstation]

    G --> H{Zustands-<br>verschlechterung?}

    H -->|Ja| I[Kreislaufstillstand auf dem Flur]
    I --> J[Reanimation / ALS-Maßnahmen]

    J --> K{ROSC erreicht?}

    K -->|Nein| L[Todesfeststellung auf dem Flur]
    L --> M[Dokumentation und Nachbereitung]
```