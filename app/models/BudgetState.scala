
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
    "Discover - somail" -> 0.0,
    "Amazon - Chase" -> 0.0,
    "Apple - Jennifer" -> 0.0,
    "Nordstrom" -> 0.0,
    "Amex - Delta" -> 0.0,
    "Amex-Home" -> 0.0,
    "Discover - Home" -> 0.0,
    "Citi" -> 0.0,
    "US BANK" -> 0.0,
    "APT BILLS" -> 0.0,
    "SAVINGS" -> 0.0,
    "Aflmly 122" -> 0.0,
    "Care Credit" -> 0.0,
    "Inspired Dentistry" -> 0.0,
    "Cox" -> 0.0,
    "Summit / Geico" -> 0.0,
    "RENT" -> 0.0,
    "Malik Cost" -> 0.0,
    "Verizon" -> 0.0
  )
) {
  def totalBills: Double = bills.values.sum
  def biweeklyIncome: Double = income / 2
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
