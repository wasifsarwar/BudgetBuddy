package models

import play.api.libs.json._

case class BudgetState(
  income: Double,
  balance: Double,
  bills: Map[String, Double]
) {
  def totalBills: Double = bills.values.sum
  def remaining: Double = income + balance - totalBills
def monthlySavings: Double = income - totalBills
  
  def aggregates: Map[String, Double] = Map(
    "Total Bills" -> totalBills,
    "Current Income" -> income,
    "Bank Balance" -> balance,
    "Remaining Balance" -> remaining
  )
}

object BudgetState {
  implicit val format: Format[BudgetState] = Json.format[BudgetState]
}
