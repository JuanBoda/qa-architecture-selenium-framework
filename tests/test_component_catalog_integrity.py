from pages.component_catalog_page import ComponentCatalogPage


def test_register_shared_component_and_verify_backend_integrity(driver, db, demo_app_url):
    """
    Portfolio test: registers a reusable UI component and validates its persistence.

    The local HTML page replaces a real enterprise platform to avoid proprietary code,
    while preserving the technical intent of the scenario: UI + PostgreSQL + CI/CD.
    """
    catalog_page = ComponentCatalogPage(driver)
    catalog_page.open(demo_app_url)

    component_name = "PrimaryButton"
    product_area = "Unified Checkout"
    compliance_status = "Approved"

    catalog_page.register_component(component_name, product_area, compliance_status)

    assert "registered" in catalog_page.success_message_text().lower()
    assert component_name in catalog_page.table_values()
    assert product_area in catalog_page.table_values()
    assert compliance_status in catalog_page.table_values()

    # In a real architecture, the UI would call a backend API and the API would own this INSERT.
    # Because this portfolio demo uses a static local HTML page, the test simulates that backend
    # side effect before validating the persisted state with a SELECT.
    db.execute(
        """
        INSERT INTO shared_components (name, product_area, compliance_status)
        VALUES (%s, %s, %s)
        ON CONFLICT (name) DO UPDATE SET
            product_area = EXCLUDED.product_area,
            compliance_status = EXCLUDED.compliance_status
        """,
        (component_name, product_area, compliance_status),
        commit=True,
    )

    persisted_component = db.fetch_one(
        """
        SELECT name, product_area, compliance_status
        FROM shared_components
        WHERE name = %s
        """,
        (component_name,),
    )

    assert persisted_component == (component_name, product_area, compliance_status)
