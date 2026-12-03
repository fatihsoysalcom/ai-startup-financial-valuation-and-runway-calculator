#!/usr/bin/env python3
"""
AI Startup Financial Valuation and Runway Calculator
Demonstrates the financial metrics (burn rate, compute cost, and runway)
discussed in the context of large-scale AI company IPOs like Anthropic.
"""

def calculate_ai_financials(funding_raised, monthly_compute_cost, monthly_operational_cost, projected_monthly_revenue):
    """Calculates burn rate, net loss, and remaining runway in months."""
    total_monthly_burn = monthly_compute_cost + monthly_operational_cost
    net_monthly_burn = total_monthly_burn - projected_monthly_revenue
    
    if net_monthly_burn <= 0:
        runway_months = float('inf')
    else:
        runway_months = funding_raised / net_monthly_burn
        
    return {
        "total_monthly_burn": total_monthly_burn,
        "net_monthly_burn": net_monthly_burn,
        "runway_months": runway_months
    }

def main():
    # Example figures inspired by large language model infrastructure costs
    funding_raised = 5000000000.0  # $5 Billion in total funding/IPO proceeds
    monthly_compute_cost = 120000000.0  # $120M for GPU clusters and training
    monthly_operational_cost = 30000000.0  # $30M for salaries, data, infrastructure
    projected_monthly_revenue = 45000000.0  # $45M from API calls and enterprise tiers
    
    print("--- Anthropic IPO Context: AI Financial Model ---")
    print(f"Initial Capital / IPO Proceeds: ${funding_raised:,.2f}")
    print(f"Monthly Compute Cost (LLM Training/Inference): ${monthly_compute_cost:,.2f}")
    print(f"Monthly Operational Cost: ${monthly_operational_cost:,.2f}")
    print(f"Projected Monthly Revenue: ${projected_monthly_revenue:,.2f}\n")
    
    metrics = calculate_ai_financials(
        funding_raised, 
        monthly_compute_cost, 
        monthly_operational_cost, 
        projected_monthly_revenue
    )
    
    print(f"Total Gross Monthly Burn: ${metrics['total_monthly_burn']:,.2f}")
    print(f"Net Monthly Burn Rate: ${metrics['net_monthly_burn']:,.2f}")
    
    if metrics['runway_months'] == float('inf'):
        print("Runway: Infinite (Company is profitable!)")
    else:
        years = metrics['runway_months'] / 12
        print(f"Estimated Financial Runway: {metrics['runway_months']:.1f} months (~{years:.1f} years)")

if __name__ == "__main__":
    main()
