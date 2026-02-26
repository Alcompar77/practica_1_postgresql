-- Table used across the examples.
-- You can safely re-run these scripts: CREATE TABLE IF NOT EXISTS is idempotent.

CREATE TABLE IF NOT EXISTS buyers (
  usr_id       INTEGER PRIMARY KEY,
  usr_name     VARCHAR(240) NOT NULL,
  usr_location VARCHAR(240) NOT NULL,
  created_at   TIMESTAMPTZ NOT NULL DEFAULT now(),

  -- Example of a basic data-quality rule
  CONSTRAINT buyers_name_nonempty CHECK (length(trim(usr_name)) > 0)
);
