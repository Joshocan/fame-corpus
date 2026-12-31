-- Candidate read-only exports for OpenELIS Global test/panel metadata.
-- These queries read catalogue tables only; they do not read patient, sample,
-- order, result, or accession records.
-- Run against the pinned OpenELIS 3.3.0 deployment and record the exact image
-- and database migration state with the resulting snapshots.

-- PostgreSQL read-only transaction: run this file as a script so all three
-- result sets are covered by the same read-only transaction.
BEGIN TRANSACTION READ ONLY;

-- Tests, including both legacy test.loinc and test_code LOINC mappings.
WITH loinc_codes AS (
    SELECT t.id AS test_id, NULLIF(BTRIM(t.loinc), '') AS code
    FROM clinlims.test AS t
    WHERE NULLIF(BTRIM(t.loinc), '') IS NOT NULL
    UNION
    SELECT tc.test_id, NULLIF(BTRIM(tc.value), '') AS code
    FROM clinlims.test_code AS tc
    JOIN clinlims.test_code_type AS tct
      ON tct.id = tc.code_type_id
    WHERE UPPER(tct.schema_name) = 'LOINC'
      AND NULLIF(BTRIM(tc.value), '') IS NOT NULL
), test_loinc AS (
    SELECT test_id, STRING_AGG(DISTINCT code, ' | ' ORDER BY code) AS codes
    FROM loinc_codes
    GROUP BY test_id
), test_samples AS (
    SELECT st.test_id,
           STRING_AGG(DISTINCT ts.description, ' | ' ORDER BY ts.description) AS sample_types
    FROM clinlims.sampletype_test AS st
    JOIN clinlims.type_of_sample AS ts
      ON ts.id = st.sample_type_id
    WHERE ts.is_active = TRUE
    GROUP BY st.test_id
)
SELECT
    t.id AS test_id,
    t.guid AS test_guid,
    t.name AS display_name,
    t.description,
    t.local_code,
    t.orderable,
    t.is_active,
    sec.id AS section_id,
    sec.name AS section_name,
    meth.id AS method_id,
    meth.name AS method_name,
    COALESCE(tl.codes, '') AS existing_loinc_codes,
    COALESCE(ts.sample_types, '') AS sample_types
FROM clinlims.test AS t
LEFT JOIN clinlims.test_section AS sec
  ON sec.id = t.test_section_id
LEFT JOIN clinlims.method AS meth
  ON meth.id = t.method_id
LEFT JOIN test_loinc AS tl
  ON tl.test_id = t.id
LEFT JOIN test_samples AS ts
  ON ts.test_id = t.id
WHERE t.orderable IS TRUE
ORDER BY t.name, t.id;

-- Panels, their member tests, and legacy panel.loinc. This database snapshot
-- may predate panel_terminology_mapping; do not assume that table exists. If
-- it exists in the target deployment, export it separately after checking its
-- deployed columns and preserve every active mapping/relationship.
SELECT
    p.id AS panel_id,
    p.name AS panel_name,
    p.description,
    p.is_active,
    NULLIF(BTRIM(p.loinc), '') AS legacy_loinc_code,
    pi.sort_order AS member_sort_order,
    pi.test_id AS member_test_id,
    t.guid AS member_test_guid,
    t.name AS member_test_name
FROM clinlims.panel AS p
LEFT JOIN clinlims.panel_item AS pi
  ON pi.panel_id = p.id
LEFT JOIN clinlims.test AS t
  ON t.id = pi.test_id
ORDER BY p.name, p.id, pi.sort_order, pi.test_id;

-- Panel sample-type constraints. Keep this as a separate relation so a panel
-- with multiple allowed sample types remains explicit.
SELECT
    p.id AS panel_id,
    p.name AS panel_name,
    st.id AS sample_type_id,
    st.description AS sample_type_name,
    st.domain AS sample_type_domain,
    st.is_active AS sample_type_active
FROM clinlims.sampletype_panel AS sp
JOIN clinlims.panel AS p
  ON p.id = sp.panel_id
JOIN clinlims.type_of_sample AS st
  ON st.id = sp.sample_type_id
ORDER BY p.id, st.id;

COMMIT;
