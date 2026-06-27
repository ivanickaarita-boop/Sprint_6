package ru.practicum.tests;

import org.junit.Test;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import ru.practicum.base.BaseTest;
import ru.practicum.constants.Urls;
import ru.practicum.pageobjects.MainPage;

import java.time.Duration;
import java.util.ArrayList;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;

public class LogoTest extends BaseTest {

    @Test
    public void scooterLogoShouldOpenMainPage() {
        MainPage mainPage = new MainPage(driver);
        mainPage.acceptCookies();
        mainPage.clickTopOrderButton();
        mainPage.clickScooterLogo();

        assertEquals(Urls.BASE_URL, driver.getCurrentUrl());
    }

    @Test
    public void yandexLogoShouldOpenDzenInNewWindow() {
        MainPage mainPage = new MainPage(driver);
        mainPage.acceptCookies();

        int oldTabsCount = driver.getWindowHandles().size();

        mainPage.clickYandexLogo();

        WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(15));
        wait.until(ExpectedConditions.numberOfWindowsToBe(oldTabsCount + 1));

        ArrayList<String> tabs = new ArrayList<>(driver.getWindowHandles());
        driver.switchTo().window(tabs.get(1));

        wait.until(driver -> driver.getCurrentUrl() != null && !driver.getCurrentUrl().equals("about:blank"));

        assertTrue(
                driver.getCurrentUrl().contains("dzen.ru")
                        || driver.getCurrentUrl().contains("ya.ru")
                        || driver.getTitle().toLowerCase().contains("дзен")
                        || driver.getTitle().toLowerCase().contains("dzen")
        );
    }
}