package ru.practicum.tests;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.junit.runners.Parameterized;
import ru.practicum.base.BaseTest;
import ru.practicum.data.OrderData;
import ru.practicum.pageobjects.MainPage;
import ru.practicum.pageobjects.OrderPage;
import ru.practicum.pageobjects.OrderSuccessPage;

import static org.junit.Assert.assertTrue;

@RunWith(Parameterized.class)
public class OrderTest extends BaseTest {

    private final OrderData orderData;
    private final boolean useTopButton;

    public OrderTest(OrderData orderData, boolean useTopButton) {
        this.orderData = orderData;
        this.useTopButton = useTopButton;
    }

    @Parameterized.Parameters
    public static Object[][] getData() {
        return new Object[][]{
                {new OrderData("Иван", "Иванов", "Москва, улица Ленина, 1", "Черкизовская", "+79991234567", "30.06.2026", "сутки", "чёрный жемчуг", "Позвонить за час"), true},
                {new OrderData("Пётр", "Петров", "Москва, улица Пушкина, 10", "Сокольники", "+79997654321", "01.07.2026", "двое суток", "серая безысходность", "Оставить у подъезда"), false}
        };
    }

    @Test
    public void orderShouldBeCreated() {
        MainPage mainPage = new MainPage(driver);
        mainPage.acceptCookies();

        if (useTopButton) {
            mainPage.clickTopOrderButton();
        } else {
            mainPage.clickBottomOrderButton();
        }

        OrderPage orderPage = new OrderPage(driver);
        orderPage.fillFirstOrderPage(orderData.name, orderData.surname, orderData.address, orderData.metro, orderData.phone);
        orderPage.fillSecondOrderPage(orderData.date, orderData.rentalPeriod, orderData.colour, orderData.comment);

        OrderSuccessPage successPage = new OrderSuccessPage(driver);

        assertTrue(successPage.isOrderCreated());
    }
}