import pytest
from conftest import page
from pages.Blog import Blog
from pages.ContactUs import ContactUs
from pages.Portfolio import Portfolio
from pages.TechnologiesPage import Technologies
from pages.verticalPage import vertical
from pages.AboutUs import AboutUs

@pytest.mark.smoke
def test_vertical(page):
    v1=vertical(page)

    v1.trading()

    v1.RetailAndEcomm()

    v1.Health()

    v1.Fintech()

    v1.CustomerApp()


@pytest.mark.smoke
def test_technology(page):
    T1=Technologies(page)

    T1.EcommDev()

    T1.MobileAppDev()

    T1.AI()

@pytest.mark.smoke
def test_AboutUs(page):
    A1=AboutUs(page)

    A1.AboutUs()

@pytest.mark.smoke
def test_Blog(page):
    B1=Blog(page)

    B1.Blog()

@pytest.mark.smoke
def test_ContactUs(page):
    C1=ContactUs(page)

    C1.ContactUs()

@pytest.mark.smoke
def test_Portfolio(page):
    P1=Portfolio(page)

    P1.Portfolio()
