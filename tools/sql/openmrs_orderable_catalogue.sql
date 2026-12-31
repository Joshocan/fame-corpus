-- Deployment catalogue export for OpenMRS orderability.
-- This query reads metadata and concept-set membership only; it does not read
-- patient, order, encounter, or observation tables.
--
-- O3's orderableConceptSets is nested in each orderTypes[] entry. If the
-- deployed app shows orderTypes: [], there are no configured entries to
-- inspect in Implementer Tools. The backend's order_type_class_map identifies
-- classes whose concepts are orderable; it does not prove which concept sets
-- the O3 UI presents. Export both facts and preserve this distinction.

-- MariaDB read-only transaction: run this file as a script, not statement by
-- statement in auto-commit mode.
START TRANSACTION READ ONLY;

-- Result 1: backend order-type to concept-class configuration.
SELECT
    ot.uuid AS order_type_uuid,
    ot.name AS order_type_name,
    ot.java_class_name AS order_java_class,
    cc.uuid AS concept_class_uuid,
    cc.name AS concept_class
FROM order_type AS ot
JOIN order_type_class_map AS otcm
  ON otcm.order_type_id = ot.order_type_id
JOIN concept_class AS cc
  ON cc.concept_class_id = otcm.concept_class_id
WHERE ot.retired = 0
  AND cc.retired = 0
ORDER BY ot.name, cc.name, ot.uuid, cc.uuid;

-- Result 2: active concepts whose class is mapped to an active order type.
SELECT
    ot.uuid AS order_type_uuid,
    ot.name AS order_type_name,
    c.uuid AS concept_uuid,
    COALESCE(n.preferred_name, n.english_name, c.short_name) AS display_name,
    cc.uuid AS concept_class_uuid,
    cc.name AS concept_class,
    c.is_set,
    COALESCE(m.loinc_codes, '') AS existing_loinc_codes
FROM concept AS c
JOIN concept_class AS cc
  ON cc.concept_class_id = c.class_id
JOIN order_type_class_map AS otcm
  ON otcm.concept_class_id = cc.concept_class_id
JOIN order_type AS ot
  ON ot.order_type_id = otcm.order_type_id
LEFT JOIN (
    SELECT
        concept_id,
        MAX(CASE WHEN locale = 'en' AND locale_preferred = 1 THEN name END) AS preferred_name,
        MIN(CASE WHEN locale = 'en' THEN name END) AS english_name
    FROM concept_name
    WHERE voided = 0
    GROUP BY concept_id
) AS n
  ON n.concept_id = c.concept_id
LEFT JOIN (
    SELECT
        crm.concept_id,
        GROUP_CONCAT(DISTINCT crt.code ORDER BY crt.code SEPARATOR ' | ') AS loinc_codes
    FROM concept_reference_map AS crm
    JOIN concept_reference_term AS crt
      ON crt.concept_reference_term_id = crm.concept_reference_term_id
    JOIN concept_reference_source AS crs
      ON crs.concept_source_id = crt.concept_source_id
    WHERE UPPER(crs.name) = 'LOINC'
      AND crt.retired = 0
    GROUP BY crm.concept_id
) AS m
  ON m.concept_id = c.concept_id
WHERE c.retired = 0
  AND cc.retired = 0
  AND ot.retired = 0
ORDER BY ot.name, cc.name, display_name, c.uuid;

-- Result 3: active LabSet panel membership. This is dictionary structure,
-- not proof that a panel is selected by the O3 orderTypes configuration.
SELECT
    parent.uuid AS panel_concept_uuid,
    COALESCE(parent_name.preferred_name, parent_name.english_name, parent.short_name) AS panel_display_name,
    parent_class.uuid AS panel_class_uuid,
    parent_class.name AS panel_class,
    child.uuid AS member_concept_uuid,
    COALESCE(child_name.preferred_name, child_name.english_name, child.short_name) AS member_display_name,
    child_class.uuid AS member_class_uuid,
    child_class.name AS member_class,
    cs.sort_weight
FROM concept_set AS cs
JOIN concept AS parent
  ON parent.concept_id = cs.concept_set
JOIN concept_class AS parent_class
  ON parent_class.concept_class_id = parent.class_id
JOIN concept AS child
  ON child.concept_id = cs.concept_id
JOIN concept_class AS child_class
  ON child_class.concept_class_id = child.class_id
LEFT JOIN (
    SELECT
        concept_id,
        MAX(CASE WHEN locale = 'en' AND locale_preferred = 1 THEN name END) AS preferred_name,
        MIN(CASE WHEN locale = 'en' THEN name END) AS english_name
    FROM concept_name
    WHERE voided = 0
    GROUP BY concept_id
) AS parent_name
  ON parent_name.concept_id = parent.concept_id
LEFT JOIN (
    SELECT
        concept_id,
        MAX(CASE WHEN locale = 'en' AND locale_preferred = 1 THEN name END) AS preferred_name,
        MIN(CASE WHEN locale = 'en' THEN name END) AS english_name
    FROM concept_name
    WHERE voided = 0
    GROUP BY concept_id
) AS child_name
  ON child_name.concept_id = child.concept_id
WHERE parent.retired = 0
  AND child.retired = 0
  AND parent_class.retired = 0
  AND child_class.retired = 0
  AND parent_class.name = 'LabSet'
ORDER BY parent.uuid, cs.sort_weight, child.uuid;

COMMIT;
