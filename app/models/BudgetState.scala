
package models

import play.api.libs.json._
import java.time.LocalDate

case class BudgetState(
  income: Double,
  balance: Double,
  startDate: String,
  endDate: String,
  bills: Map[String, Double] = Map(
    "Citi - Costco" -> 0.0,
    "Discover - Sornali" -> 0.0,
    "Amazon - Chase" -> 0.0,
    "Apple - Goldman Sachs" -> 0.0,
    "Nordstrom" -> 0.0,
    "Amex - Delta" -> 0.0,
    "Amex - Ammu" -> 0.0,
    "Discover - Ammu" -> 0.0,
    "Citi - Sornali" -> 0.0,
    "US-Bank" -> 0.0,
    "Apartment APS Bill" -> 0.0,
    "Savings" -> 0.0,
    "Verizon" -> 0.0,
    "Xfinity" -> 0.0,
    "Care Credit" -> 0.0,
    "Inspired Dentistry" -> 0.0,
    "Cox" -> 0.0,
    "Subaru" -> 0.0,
    "Insurance" -> 0.0,
    "Rent" -> 0.0,
    "Shannon Sessions" -> 0.0,
    "Dr Sur Sessions" -> 0.0,
    "Dr Malak Sessions" -> 0.0,
    "Tesla (lease + FSD)" -> 0.0
  )
) {
  def totalBills: Double = bills.values.sum
  def biweeklyIncome: Double = income
  def remaining: Double = income + balance - totalBills
  def monthlySavings: Double = income - totalBills

  def aggregates: Map[String, Double] = Map(
    "Total Bills" -> totalBills,
    "Biweekly Income" -> biweeklyIncome,
    "Bank Balance" -> balance,
    "Remaining Balance" -> remaining
  )
}

object BudgetState {
  implicit val format: Format[BudgetState] = Json.format[BudgetState]
}
