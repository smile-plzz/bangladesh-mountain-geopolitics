-- The Mountains of Bangladesh — central evidence database
-- Portable across SQLite (prototype) and PostgreSQL (production).
-- Base tables follow PROJECT_CHARTER.md §7.4; extension tables implement §7.5.
-- Controlled vocabularies (§7.3) are enforced with CHECK constraints.

PRAGMA foreign_keys = ON; -- SQLite only; ignored/remove for PostgreSQL

CREATE TABLE agents (
    agent_id    TEXT PRIMARY KEY,           -- 'A00' .. 'A13'
    name        TEXT NOT NULL,
    specialty   TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'planned'
);

CREATE TABLE sources (
    source_id         TEXT PRIMARY KEY,     -- 'SRC-0001'
    title             TEXT NOT NULL,
    author            TEXT,
    publisher         TEXT,
    url               TEXT,
    archive_url       TEXT,
    publication_date  TEXT,                 -- ISO 8601; partial dates allowed ('1997', '1997-12')
    source_type       TEXT,                 -- primary_document | academic | institutional | journalism | community | official_statement | organisational_statement
    source_layer      INTEGER CHECK (source_layer BETWEEN 1 AND 5),
    language          TEXT,
    independence      TEXT CHECK (independence IN ('independent','partially_independent','derivative','unknown')),
    geographic_coverage TEXT,
    historical_period TEXT,
    access_date       TEXT,
    accessed_directly INTEGER NOT NULL DEFAULT 0, -- 1 = agent read the document itself, 0 = known only via secondary reference/search
    limitations       TEXT,
    collected_by      TEXT REFERENCES agents(agent_id),
    notes             TEXT
);

CREATE TABLE source_versions (                -- §7.5 source versioning and archived references
    source_id     TEXT REFERENCES sources(source_id),
    version_label TEXT NOT NULL,
    retrieved_at  TEXT NOT NULL,
    archive_url   TEXT,
    content_hash  TEXT,
    PRIMARY KEY (source_id, version_label)
);

CREATE TABLE actors (
    actor_id          TEXT PRIMARY KEY,     -- 'ACT-PCJSS'
    name              TEXT NOT NULL,
    category          TEXT NOT NULL,        -- state_institution | political_party | armed_organisation | community | foreign_state | foreign_non_state | international_org | civil_society | individual
    description       TEXT,
    origin            TEXT,
    start_date        TEXT,
    end_date          TEXT,
    objectives        TEXT,
    historical_status TEXT,
    evidence_notes    TEXT
);

CREATE TABLE actor_aliases (                  -- §7.5 historical names and aliases
    actor_id   TEXT REFERENCES actors(actor_id),
    alias      TEXT NOT NULL,
    language   TEXT,
    valid_from TEXT,
    valid_to   TEXT,
    source_id  TEXT REFERENCES sources(source_id),
    PRIMARY KEY (actor_id, alias)
);

CREATE TABLE locations (
    location_id        TEXT PRIMARY KEY,    -- 'LOC-BD-BAN'
    name               TEXT NOT NULL,
    country            TEXT NOT NULL,
    admin_level        TEXT,                -- country | division | district | upazila | union | state | township | region
    parent_location_id TEXT REFERENCES locations(location_id),
    geometry_reference TEXT                 -- deliberately coarse; no operational coordinates
);

CREATE TABLE events (
    event_id            TEXT PRIMARY KEY,   -- 'EVT-1997-0001'
    title               TEXT NOT NULL,
    event_type          TEXT NOT NULL,      -- political | military | communal | diplomatic | humanitarian | legal | administrative | economic
    start_date          TEXT,
    end_date            TEXT,
    date_precision      TEXT CHECK (date_precision IN ('day','month','year','decade','range','unknown')),
    location_id         TEXT REFERENCES locations(location_id),
    summary             TEXT,
    established_facts   TEXT,
    competing_accounts  TEXT,
    civilian_impact     TEXT,
    state_response      TEXT,
    investigation       TEXT,
    verification_status TEXT CHECK (verification_status IN ('verified','corroborated','reported','contested','unverified','disputed_attribution'))
);

CREATE TABLE claims (
    claim_id            TEXT PRIMARY KEY,   -- 'CLM-HIST-0001'
    statement           TEXT NOT NULL,
    subject             TEXT,
    claim_type          TEXT NOT NULL CHECK (claim_type IN ('fact','allegation','official_statement','interpretation','estimate','hypothesis')),
    event_id            TEXT REFERENCES events(event_id),
    event_date          TEXT,
    verification_status TEXT NOT NULL CHECK (verification_status IN ('verified','corroborated','reported','contested','unverified','disputed_attribution')),
    confidence          TEXT NOT NULL CHECK (confidence IN ('high','medium','low','insufficient_evidence')),
    confidence_rationale TEXT,
    contradictory_evidence TEXT,
    assessed_by         TEXT REFERENCES agents(agent_id),
    report_id           TEXT,
    assessment_notes    TEXT
);

CREATE TABLE claim_assessment_history (       -- §7.5 audit log; never overwrite a finding
    history_id          INTEGER PRIMARY KEY,
    claim_id            TEXT REFERENCES claims(claim_id),
    changed_at          TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    changed_by          TEXT REFERENCES agents(agent_id),
    old_verification_status TEXT,
    new_verification_status TEXT,
    old_confidence      TEXT,
    new_confidence      TEXT,
    reason              TEXT NOT NULL
);

CREATE TABLE evidence (
    evidence_id        TEXT PRIMARY KEY,
    claim_id           TEXT REFERENCES claims(claim_id),
    source_id          TEXT REFERENCES sources(source_id),
    direction          TEXT NOT NULL CHECK (direction IN ('supports','contradicts','contextualises','neutral')),
    excerpt            TEXT,
    page_reference     TEXT,
    independence_notes TEXT
);

CREATE TABLE estimates (                       -- §7.5 multiple competing estimates (population etc.)
    estimate_id   TEXT PRIMARY KEY,
    measure       TEXT NOT NULL,              -- e.g. 'population: Bandarban district, all groups'
    value_low     REAL,
    value_high    REAL,
    unit          TEXT,
    reference_date TEXT NOT NULL,
    geographic_boundary TEXT NOT NULL,
    methodology   TEXT NOT NULL,
    source_id     TEXT REFERENCES sources(source_id),
    notes         TEXT
);

CREATE TABLE actor_relationships (
    relationship_id     TEXT PRIMARY KEY,
    actor_a             TEXT REFERENCES actors(actor_id),
    actor_b             TEXT REFERENCES actors(actor_id),
    relationship_type   TEXT NOT NULL,        -- split_from | rival | allied_alleged | negotiated_with | administers | signatory | ...
    valid_from          TEXT,
    valid_to            TEXT,
    verification_status TEXT CHECK (verification_status IN ('verified','corroborated','reported','contested','unverified','disputed_attribution')),
    supporting_claim_id TEXT REFERENCES claims(claim_id)
);

CREATE TABLE event_participants (
    event_id           TEXT REFERENCES events(event_id),
    actor_id           TEXT REFERENCES actors(actor_id),
    involvement_type   TEXT,
    attribution_status TEXT CHECK (attribution_status IN ('established','officially_alleged','claimed_by_actor','denied_by_actor','disputed','unknown')),
    PRIMARY KEY (event_id, actor_id)
);

CREATE TABLE policies (
    policy_id     TEXT PRIMARY KEY,           -- 'POL-1900-REG'
    title         TEXT NOT NULL,
    institution   TEXT,
    date          TEXT,
    legal_status  TEXT,                       -- in_force | amended | repealed | contested_in_court | partially_implemented
    subject       TEXT,
    source_id     TEXT REFERENCES sources(source_id)
);

CREATE TABLE accord_provisions (               -- §9 special case: 1997 Accord provision tracker
    provision_id          TEXT PRIMARY KEY,   -- 'ACC-A-1' (Part A, clause 1)
    part                  TEXT NOT NULL,      -- A | B | C | D
    clause                TEXT NOT NULL,
    original_wording      TEXT,
    responsible_institution TEXT,
    required_action       TEXT,
    legislative_requirement TEXT,
    administrative_requirement TEXT,
    evidence_of_implementation TEXT,
    government_assessment TEXT,
    pcjss_assessment      TEXT,
    independent_assessment TEXT,
    current_status        TEXT,
    outstanding_issues    TEXT,
    last_reviewed         TEXT
);

CREATE TABLE tasks (
    task_id          TEXT PRIMARY KEY,
    agent_id         TEXT REFERENCES agents(agent_id),
    work_package     TEXT NOT NULL,
    title            TEXT NOT NULL,
    status           TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','assigned','researching','evidence_collection','drafting','peer_review','revision_required','verification','approved','integrated','blocked')),
    priority         TEXT,
    output_reference TEXT
);

CREATE TABLE task_dependencies (
    task_id    TEXT REFERENCES tasks(task_id),
    depends_on TEXT REFERENCES tasks(task_id),
    PRIMARY KEY (task_id, depends_on)
);

CREATE TABLE reports (
    report_id       TEXT PRIMARY KEY,
    agent_id        TEXT REFERENCES agents(agent_id),
    title           TEXT NOT NULL,
    version         TEXT,
    status          TEXT,
    repository_path TEXT,
    created_at      TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_claims_status ON claims(verification_status);
CREATE INDEX idx_evidence_claim ON evidence(claim_id);
CREATE INDEX idx_evidence_source ON evidence(source_id);
CREATE INDEX idx_events_date ON events(start_date);
