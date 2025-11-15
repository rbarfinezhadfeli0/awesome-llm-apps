# create_trip_plan_tables.sql - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/migrations/create_trip_plan_tables.sql`

**Total Keywords:** 75


## A

### `automatically`
- **Occurrences:** 1
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## B

### `BEFORE`
- **Occurrences:** 2
- **Context:** `BEFORE UPDATE ON trip_plan_status`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `BEGIN`
- **Occurrences:** 1
- **Context:** `BEGIN`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `before`
- **Occurrences:** 2
- **Context:** `BEFORE UPDATE ON trip_plan_status`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `begin`
- **Occurrences:** 1
- **Context:** `BEGIN`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## C

### `CONSTRAINT`
- **Occurrences:** 2
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `CREATE`
- **Occurrences:** 14
- **Context:** `-- Create trip_plan_status table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `Create`
- **Occurrences:** 14
- **Context:** `-- Create trip_plan_status table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `completedat`
- **Occurrences:** 1
- **Context:** `"completedAt" timestamp without time zone,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `constraint`
- **Occurrences:** 2
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `create`
- **Occurrences:** 14
- **Context:** `-- Create trip_plan_status table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `createdat`
- **Occurrences:** 2
- **Context:** `"createdAt" timestamp without time zone NOT NULL DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `current_timestamp`
- **Occurrences:** 5
- **Context:** `"createdAt" timestamp without time zone NOT NULL DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `currentstep`
- **Occurrences:** 1
- **Context:** `"currentStep" text,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## D

### `DEFAULT`
- **Occurrences:** 5
- **Context:** `status text NOT NULL DEFAULT 'pending',`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `default`
- **Occurrences:** 5
- **Context:** `status text NOT NULL DEFAULT 'pending',`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## E

### `EACH`
- **Occurrences:** 2
- **Context:** `FOR EACH ROW`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `END`
- **Occurrences:** 1
- **Context:** `END;`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `EXECUTE`
- **Occurrences:** 2
- **Context:** `EXECUTE FUNCTION update_updated_at_column();`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `EXISTS`
- **Occurrences:** 4
- **Context:** `CREATE TABLE IF NOT EXISTS trip_plan_status (`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `each`
- **Occurrences:** 2
- **Context:** `FOR EACH ROW`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `end`
- **Occurrences:** 1
- **Context:** `END;`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `error text,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `execute`
- **Occurrences:** 2
- **Context:** `EXECUTE FUNCTION update_updated_at_column();`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `exists`
- **Occurrences:** 4
- **Context:** `CREATE TABLE IF NOT EXISTS trip_plan_status (`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## F

### `FUNCTION`
- **Occurrences:** 3
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `faster`
- **Occurrences:** 2
- **Context:** `-- Create index on tripPlanId for faster lookups`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `function`
- **Occurrences:** 3
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## I

### `INDEX`
- **Occurrences:** 4
- **Context:** `-- Create index on tripPlanId for faster lookups`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `idx_trip_plan_output_trip_plan_id`
- **Occurrences:** 1
- **Context:** `CREATE INDEX IF NOT EXISTS idx_trip_plan_output_trip_plan_id ON trip_plan_output("tripPlanId");`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `idx_trip_plan_status_trip_plan_id`
- **Occurrences:** 1
- **Context:** `CREATE INDEX IF NOT EXISTS idx_trip_plan_status_trip_plan_id ON trip_plan_status("tripPlanId");`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `index`
- **Occurrences:** 4
- **Context:** `-- Create index on tripPlanId for faster lookups`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `itinerary`
- **Occurrences:** 1
- **Context:** `itinerary text NOT NULL,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## K

### `KEY`
- **Occurrences:** 2
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `key`
- **Occurrences:** 2
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## L

### `language`
- **Occurrences:** 1
- **Context:** `$$ language 'plpgsql';`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `lookups`
- **Occurrences:** 2
- **Context:** `-- Create index on tripPlanId for faster lookups`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## N

### `NEW`
- **Occurrences:** 2
- **Context:** `NEW."updatedAt" = CURRENT_TIMESTAMP;`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `NOT`
- **Occurrences:** 14
- **Context:** `CREATE TABLE IF NOT EXISTS trip_plan_status (`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `new`
- **Occurrences:** 2
- **Context:** `NEW."updatedAt" = CURRENT_TIMESTAMP;`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `not`
- **Occurrences:** 14
- **Context:** `CREATE TABLE IF NOT EXISTS trip_plan_status (`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## P

### `PRIMARY`
- **Occurrences:** 2
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `pending`
- **Occurrences:** 1
- **Context:** `status text NOT NULL DEFAULT 'pending',`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `plpgsql`
- **Occurrences:** 1
- **Context:** `$$ language 'plpgsql';`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `primary`
- **Occurrences:** 2
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## R

### `REPLACE`
- **Occurrences:** 1
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `RETURNS`
- **Occurrences:** 1
- **Context:** `RETURNS TRIGGER AS $$`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `ROW`
- **Occurrences:** 2
- **Context:** `FOR EACH ROW`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `RETURNS TRIGGER AS $$`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `row`
- **Occurrences:** 2
- **Context:** `FOR EACH ROW`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## S

### `startedat`
- **Occurrences:** 1
- **Context:** `"startedAt" timestamp without time zone,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `status`
- **Occurrences:** 1
- **Context:** `status text NOT NULL DEFAULT 'pending',`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `summary`
- **Occurrences:** 1
- **Context:** `summary text,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## T

### `TABLE`
- **Occurrences:** 4
- **Context:** `-- Create trip_plan_status table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `TRIGGER`
- **Occurrences:** 6
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `table`
- **Occurrences:** 4
- **Context:** `-- Create trip_plan_status table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `text`
- **Occurrences:** 9
- **Context:** `id text NOT NULL,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `time`
- **Occurrences:** 6
- **Context:** `"startedAt" timestamp without time zone,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `timestamp`
- **Occurrences:** 7
- **Context:** `"startedAt" timestamp without time zone,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `trigger`
- **Occurrences:** 6
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `trip_plan_output`
- **Occurrences:** 5
- **Context:** `-- Create trip_plan_output table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `trip_plan_output_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT trip_plan_output_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `trip_plan_status`
- **Occurrences:** 5
- **Context:** `-- Create trip_plan_status table`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `trip_plan_status_pkey`
- **Occurrences:** 1
- **Context:** `CONSTRAINT trip_plan_status_pkey PRIMARY KEY (id)`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `tripplanid`
- **Occurrences:** 6
- **Context:** `"tripPlanId" text NOT NULL,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## U

### `UPDATE`
- **Occurrences:** 3
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `update_trip_plan_output_updated_at`
- **Occurrences:** 1
- **Context:** `CREATE TRIGGER update_trip_plan_output_updated_at`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `update_trip_plan_status_updated_at`
- **Occurrences:** 1
- **Context:** `CREATE TRIGGER update_trip_plan_status_updated_at`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `update_updated_at_column`
- **Occurrences:** 3
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `updated_at`
- **Occurrences:** 1
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

### `updatedat`
- **Occurrences:** 3
- **Context:** `"updatedAt" timestamp without time zone NOT NULL DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## W

### `without`
- **Occurrences:** 6
- **Context:** `"startedAt" timestamp without time zone,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)


## Z

### `zone`
- **Occurrences:** 6
- **Context:** `"startedAt" timestamp without time zone,`
- **See:** [create_trip_plan_tables.sql docs](./create_trip_plan_tables_docs.md)

