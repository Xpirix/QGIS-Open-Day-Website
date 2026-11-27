import { test as base, expect } from "@playwright/test";
import { Sidebar } from "./fixtures/sidebar";

type SidebarFixtures = {
    sidebar: Sidebar;
};

const test = base.extend<SidebarFixtures>({
    sidebar: async ({ page }, use) => {
        const sidebar = new Sidebar(page);
        await use(sidebar);
    },
});

test.describe("Sidebar navigation", () => {
    test.beforeEach(async ({ page }) => {
        await page.goto("/");
    });

    test("Home link is visible", async ({ sidebar }) => {
        await expect(sidebar.sidebar).toBeVisible();
        await expect(sidebar.homeLink).toBeVisible();
    });

    test("Year toggle opens its months and a month page lists sessions", async ({
        page,
        sidebar,
    }) => {
        await expect(sidebar.firstMonthLink).toBeHidden();
        await sidebar.firstYearToggle.click();
        await expect(sidebar.firstYearToggle).toHaveAttribute("aria-expanded", "true");
        await expect(sidebar.firstMonthLink).toBeVisible();

        await sidebar.firstMonthLink.click();
        await expect(page).toHaveURL(/\/events\/\d{4}\/\d{2}\//);
        await expect(sidebar.sidebar).toBeVisible();
        await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
        await expect(page.locator(".topic-card").first()).toBeVisible();
    });
});

