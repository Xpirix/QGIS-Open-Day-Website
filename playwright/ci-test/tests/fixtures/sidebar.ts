import type { Page, Locator } from "@playwright/test";

export class Sidebar {
    public readonly sidebar: Locator;
    public readonly homeLink: Locator;
    /** Button that opens the month list of the newest year. */
    public readonly firstYearToggle: Locator;
    /** First month link inside the newest year. */
    public readonly firstMonthLink: Locator;

    constructor(public readonly page: Page) {
        this.sidebar = this.page.locator("#sidebar");
        this.homeLink = this.sidebar.getByRole("link", { name: "Home" });
        this.firstYearToggle = this.sidebar.locator(".sidebar-toggle").first();
        this.firstMonthLink = this.sidebar.locator('ul[id^="year-"]').first().locator("li a").first();
    }
}
