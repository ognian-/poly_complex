PRAGMA foreign_keys = ON;

CREATE TABLE atlas_meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
) WITHOUT ROWID;

CREATE TABLE nodes (
  id TEXT PRIMARY KEY,
  ordinal INTEGER NOT NULL UNIQUE,
  rank INTEGER,
  lineage TEXT,
  status TEXT,
  carrier TEXT,
  payload_json TEXT NOT NULL
);

CREATE TABLE edges (
  id TEXT PRIMARY KEY,
  ordinal INTEGER NOT NULL UNIQUE,
  source TEXT,
  target TEXT,
  kind TEXT,
  strength TEXT,
  lossy INTEGER,
  open_frontier INTEGER,
  reflects INTEGER,
  payload_json TEXT NOT NULL
);

CREATE TABLE higher_cells (
  id TEXT PRIMARY KEY,
  ordinal INTEGER NOT NULL UNIQUE,
  name TEXT,
  rank INTEGER,
  status TEXT,
  payload_json TEXT NOT NULL
);

CREATE TABLE incidence (
  cell_id TEXT NOT NULL REFERENCES higher_cells(id) ON DELETE CASCADE,
  position INTEGER NOT NULL,
  target_id TEXT NOT NULL,
  resolved INTEGER NOT NULL CHECK (resolved IN (0, 1)),
  PRIMARY KEY (cell_id, position)
) WITHOUT ROWID;

CREATE TABLE routes (
  id TEXT PRIMARY KEY,
  ordinal INTEGER NOT NULL UNIQUE,
  role TEXT,
  status TEXT,
  evidence TEXT,
  payload_json TEXT NOT NULL
);

CREATE TABLE route_steps (
  route_id TEXT NOT NULL REFERENCES routes(id) ON DELETE CASCADE,
  position INTEGER NOT NULL,
  operation TEXT NOT NULL,
  PRIMARY KEY (route_id, position)
) WITHOUT ROWID;

CREATE TABLE residual_signatures (
  id TEXT PRIMARY KEY,
  ordinal INTEGER NOT NULL UNIQUE,
  carrier TEXT,
  observer TEXT,
  kernel TEXT,
  zero_means TEXT,
  payload_json TEXT NOT NULL
);

CREATE TABLE record_guards (
  collection TEXT NOT NULL,
  record_id TEXT NOT NULL,
  position INTEGER NOT NULL,
  guard TEXT NOT NULL,
  PRIMARY KEY (collection, record_id, position)
) WITHOUT ROWID;

CREATE TABLE record_evidence (
  collection TEXT NOT NULL,
  record_id TEXT NOT NULL,
  position INTEGER NOT NULL,
  evidence TEXT NOT NULL,
  PRIMARY KEY (collection, record_id, position)
) WITHOUT ROWID;

CREATE TABLE global_frontiers (
  ordinal INTEGER PRIMARY KEY,
  frontier TEXT NOT NULL
);

CREATE INDEX idx_nodes_rank_lineage ON nodes(rank, lineage);
CREATE INDEX idx_nodes_status ON nodes(status);
CREATE INDEX idx_edges_source_kind ON edges(source, kind);
CREATE INDEX idx_edges_target_kind ON edges(target, kind);
CREATE INDEX idx_edges_status ON edges(strength, open_frontier);
CREATE INDEX idx_incidence_target ON incidence(target_id, resolved);
CREATE INDEX idx_routes_status_role ON routes(status, role);
CREATE INDEX idx_route_steps_operation ON route_steps(operation, position);
CREATE INDEX idx_residual_observer ON residual_signatures(observer);
CREATE INDEX idx_guards_guard ON record_guards(guard);
CREATE INDEX idx_evidence_path ON record_evidence(evidence);
