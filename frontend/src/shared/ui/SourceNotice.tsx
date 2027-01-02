import { t } from "@/shared/i18n";

import styles from "./SourceNotice.module.css";

import { correspondingSource } from "./sourceUrl";

export function SourceNotice() {
  return (
    <p className={styles.notice}>
      <span>© 2026–2027 Journal contributors. {t("sourceNotice.noWarranty")}</span>{" "}
      <a href={correspondingSource()} target="_blank" rel="noopener noreferrer">
        {t("sourceNotice.source")}
      </a>
      <span aria-hidden="true"> · </span>
      <a href="/licenses/AGPL-3.0.txt" target="_blank" rel="noopener noreferrer">
        AGPL-3.0
      </a>
    </p>
  );
}
