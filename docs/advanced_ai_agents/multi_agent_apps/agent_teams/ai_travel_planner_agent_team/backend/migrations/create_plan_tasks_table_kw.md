# create_plan_tasks_table.sql - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/migrations/create_plan_tasks_table.sql`

**Total Keywords:** 83


## A

### `automatically`
- **Occurrences:** 1
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## B

### `BEFORE`
- **Occurrences:** 1
- **Context:** `BEFORE UPDATE ON plan_tasks`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `BEGIN`
- **Occurrences:** 1
- **Context:** `BEGIN`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `before`
- **Occurrences:** 1
- **Context:** `BEFORE UPDATE ON plan_tasks`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `begin`
- **Occurrences:** 1
- **Context:** `BEGIN`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## C

### `CREATE`
- **Occurrences:** 11
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `Create`
- **Occurrences:** 11
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `create`
- **Occurrences:** 11
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `created_at`
- **Occurrences:** 1
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `current_timestamp`
- **Occurrences:** 3
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## D

### `DEFAULT`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `default`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## E

### `EACH`
- **Occurrences:** 1
- **Context:** `FOR EACH ROW`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `END`
- **Occurrences:** 1
- **Context:** `END;`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `ENUM`
- **Occurrences:** 2
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `EXECUTE`
- **Occurrences:** 1
- **Context:** `EXECUTE FUNCTION update_updated_at_column();`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `EXISTS`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS plan_tasks (`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `each`
- **Occurrences:** 1
- **Context:** `FOR EACH ROW`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `end`
- **Occurrences:** 1
- **Context:** `END;`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `enum`
- **Occurrences:** 2
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `CREATE TYPE plan_task_status AS ENUM ('queued', 'in_progress', 'success', 'error');`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `error_message`
- **Occurrences:** 1
- **Context:** `error_message VARCHAR(500),`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `execute`
- **Occurrences:** 1
- **Context:** `EXECUTE FUNCTION update_updated_at_column();`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `exists`
- **Occurrences:** 3
- **Context:** `CREATE TABLE IF NOT EXISTS plan_tasks (`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## F

### `FUNCTION`
- **Occurrences:** 2
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `faster`
- **Occurrences:** 2
- **Context:** `-- Create index on trip_plan_id for faster lookups`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `filtering`
- **Occurrences:** 1
- **Context:** `-- Create index on status for faster filtering`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `function`
- **Occurrences:** 2
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## I

### `INDEX`
- **Occurrences:** 4
- **Context:** `-- Create index on trip_plan_id for faster lookups`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `idx_plan_tasks_status`
- **Occurrences:** 1
- **Context:** `CREATE INDEX IF NOT EXISTS idx_plan_tasks_status ON plan_tasks(status);`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `idx_plan_tasks_trip_plan_id`
- **Occurrences:** 1
- **Context:** `CREATE INDEX IF NOT EXISTS idx_plan_tasks_trip_plan_id ON plan_tasks(trip_plan_id);`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `in_progress`
- **Occurrences:** 1
- **Context:** `CREATE TYPE plan_task_status AS ENUM ('queued', 'in_progress', 'success', 'error');`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `index`
- **Occurrences:** 4
- **Context:** `-- Create index on trip_plan_id for faster lookups`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `input_data`
- **Occurrences:** 1
- **Context:** `input_data JSONB NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## J

### `JSONB`
- **Occurrences:** 2
- **Context:** `input_data JSONB NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `jsonb`
- **Occurrences:** 2
- **Context:** `input_data JSONB NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## K

### `KEY`
- **Occurrences:** 1
- **Context:** `id SERIAL PRIMARY KEY,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `key`
- **Occurrences:** 1
- **Context:** `id SERIAL PRIMARY KEY,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## L

### `language`
- **Occurrences:** 1
- **Context:** `$$ language 'plpgsql';`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `lookups`
- **Occurrences:** 1
- **Context:** `-- Create index on trip_plan_id for faster lookups`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## N

### `NEW`
- **Occurrences:** 2
- **Context:** `NEW.updated_at = CURRENT_TIMESTAMP;`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `NOT`
- **Occurrences:** 7
- **Context:** `CREATE TABLE IF NOT EXISTS plan_tasks (`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `new`
- **Occurrences:** 2
- **Context:** `NEW.updated_at = CURRENT_TIMESTAMP;`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `not`
- **Occurrences:** 7
- **Context:** `CREATE TABLE IF NOT EXISTS plan_tasks (`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## O

### `output_data`
- **Occurrences:** 1
- **Context:** `output_data JSONB,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## P

### `PRIMARY`
- **Occurrences:** 1
- **Context:** `id SERIAL PRIMARY KEY,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `plan_task_status`
- **Occurrences:** 2
- **Context:** `CREATE TYPE plan_task_status AS ENUM ('queued', 'in_progress', 'success', 'error');`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `plan_tasks`
- **Occurrences:** 5
- **Context:** `-- Create plan_tasks table`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `plpgsql`
- **Occurrences:** 1
- **Context:** `$$ language 'plpgsql';`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `primary`
- **Occurrences:** 1
- **Context:** `id SERIAL PRIMARY KEY,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## Q

### `queued`
- **Occurrences:** 1
- **Context:** `CREATE TYPE plan_task_status AS ENUM ('queued', 'in_progress', 'success', 'error');`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## R

### `REPLACE`
- **Occurrences:** 1
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `RETURNS`
- **Occurrences:** 1
- **Context:** `RETURNS TRIGGER AS $$`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `ROW`
- **Occurrences:** 1
- **Context:** `FOR EACH ROW`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `RETURNS TRIGGER AS $$`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `row`
- **Occurrences:** 1
- **Context:** `FOR EACH ROW`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## S

### `SERIAL`
- **Occurrences:** 1
- **Context:** `id SERIAL PRIMARY KEY,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `serial`
- **Occurrences:** 1
- **Context:** `id SERIAL PRIMARY KEY,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `status`
- **Occurrences:** 4
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `CREATE TYPE plan_task_status AS ENUM ('queued', 'in_progress', 'success', 'error');`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## T

### `TABLE`
- **Occurrences:** 2
- **Context:** `-- Create plan_tasks table`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `TIME`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `TIMESTAMP`
- **Occurrences:** 3
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `TRIGGER`
- **Occurrences:** 3
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `TYPE`
- **Occurrences:** 2
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `table`
- **Occurrences:** 2
- **Context:** `-- Create plan_tasks table`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `task`
- **Occurrences:** 1
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `task_type`
- **Occurrences:** 1
- **Context:** `task_type VARCHAR(50) NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `time`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `timestamp`
- **Occurrences:** 3
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `trigger`
- **Occurrences:** 3
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `trip_plan_id`
- **Occurrences:** 3
- **Context:** `trip_plan_id VARCHAR(50) NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `type`
- **Occurrences:** 2
- **Context:** `-- Create enum type for task status`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## U

### `UPDATE`
- **Occurrences:** 2
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `update`
- **Occurrences:** 2
- **Context:** `-- Create trigger to automatically update updated_at timestamp`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `update_plan_tasks_updated_at`
- **Occurrences:** 1
- **Context:** `CREATE TRIGGER update_plan_tasks_updated_at`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `update_updated_at_column`
- **Occurrences:** 2
- **Context:** `CREATE OR REPLACE FUNCTION update_updated_at_column()`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `updated_at`
- **Occurrences:** 3
- **Context:** `updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## V

### `VARCHAR`
- **Occurrences:** 3
- **Context:** `trip_plan_id VARCHAR(50) NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `varchar`
- **Occurrences:** 3
- **Context:** `trip_plan_id VARCHAR(50) NOT NULL,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)


## Z

### `ZONE`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

### `zone`
- **Occurrences:** 2
- **Context:** `created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,`
- **See:** [create_plan_tasks_table.sql docs](./create_plan_tasks_table_docs.md)

