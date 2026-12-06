from src.common.config import CATALOG, SILVER_SCHEMA, table


def test_table_builds_three_level_name():
    assert table(SILVER_SCHEMA, "orders_cleaned") == f"{CATALOG}.{SILVER_SCHEMA}.orders_cleaned"


def test_env_uc_holds_only_non_secret_layout_keys():
    from pathlib import Path

    from dotenv import dotenv_values

    keys = set(dotenv_values(Path(__file__).resolve().parents[1] / ".env.uc"))
    assert keys == {
        "UC_CATALOG",
        "UC_BRONZE_SCHEMA",
        "UC_SILVER_SCHEMA",
        "UC_GOLD_SCHEMA",
        "UC_LANDING_VOLUME",
        "SOURCE_VOLUME_PATH",
    }
