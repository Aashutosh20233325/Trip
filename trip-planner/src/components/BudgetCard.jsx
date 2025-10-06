function BudgetCard({ budget }) {
  return (
    <div className="card p-4 bg-white shadow rounded">
      <h3 className="text-lg font-semibold">Budget</h3>
      <p>Route: {budget.route}</p>
      <p>Estimated Cost: ${budget.estimated_cost}</p>
    </div>
  );
}

export default BudgetCard;
