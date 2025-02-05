
import React, { useState, useEffect } from 'react';
import { Box, Container, Grid, TextField, Typography, Paper } from '@mui/material';
import { ThemeProvider, createTheme } from '@mui/material/styles';

interface Bills {
  [key: string]: number;
}

interface BudgetState {
  income: number;
  balance: number;
  bills: Bills;
}

const theme = createTheme();

const App: React.FC = () => {
  const [budget, setBudget] = useState<BudgetState>({
    income: 0,
    balance: 0,
    bills: {
      'Citi - Costco': 0,
      'Discover - Sornali': 0,
      'Amazon - Chase': 0,
      'Apple - Goldman Sachs': 0,
      'Nordstrom': 0,
      'Amex - Delta': 0,
      'Amex - Ammu': 0,
      'Discover - Ammu': 0,
      'Citi - Sornali': 0,
      'US-Bank': 0,
      'Apartment APS Bill': 0,
      'Savings': 0,
      'Verizon': 0,
      'Xfinity': 0,
      'Care Credit': 0,
      'Inspired Dentistry': 0,
      'Cox': 0,
      'Subaru': 0,
      'Insurance': 0,
      'Rent': 0,
      'Shannon Sessions': 0,
      'Dr Sur Sessions': 0,
      'Dr Malak Sessions': 0,
      'Tesla (lease + FSD)': 0
    }
  });

  useEffect(() => {
    fetchBudget();
  }, []);

  const fetchBudget = async () => {
    try {
      const response = await fetch('http://0.0.0.0:9000/api/budget');
      const data = await response.json();
      setBudget(data);
    } catch (error) {
      console.error('Error fetching budget:', error);
    }
  };

  const updateBudget = async () => {
    try {
      await fetch('http://0.0.0.0:9000/api/budget', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(budget),
      });
    } catch (error) {
      console.error('Error updating budget:', error);
    }
  };

  const handleInputChange = (field: string, value: string) => {
    const numValue = parseFloat(value) || 0;
    if (field === 'income' || field === 'balance') {
      setBudget(prev => ({ ...prev, [field]: numValue }));
    } else {
      setBudget(prev => ({
        ...prev,
        bills: { ...prev.bills, [field]: numValue }
      }));
    }
  };

  const totalBills = Object.values(budget.bills).reduce((a, b) => a + b, 0);
  const remaining = budget.income + budget.balance - totalBills;

  return (
    <ThemeProvider theme={theme}>
      <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
        <Typography variant="h3" gutterBottom>Budget Tracker</Typography>

        <Grid container spacing={3}>
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 2 }}>
              <Typography variant="h6">Income & Balance</Typography>
              <TextField
                fullWidth
                label="Monthly Income"
                type="number"
                value={budget.income}
                onChange={(e) => handleInputChange('income', e.target.value)}
                sx={{ mt: 2 }}
              />
              <TextField
                fullWidth
                label="Current Balance"
                type="number"
                value={budget.balance}
                onChange={(e) => handleInputChange('balance', e.target.value)}
                sx={{ mt: 2 }}
              />
            </Paper>
          </Grid>

          <Grid item xs={12} md={8}>
            <Paper sx={{ p: 2 }}>
              <Typography variant="h6">Monthly Bills</Typography>
              <Grid container spacing={2}>
                {Object.entries(budget.bills).map(([category, amount]) => (
                  <Grid item xs={12} sm={6} key={category}>
                    <TextField
                      fullWidth
                      label={category}
                      type="number"
                      value={amount}
                      onChange={(e) => handleInputChange(category, e.target.value)}
                    />
                  </Grid>
                ))}
              </Grid>
            </Paper>
          </Grid>

          <Grid item xs={12}>
            <Paper sx={{ p: 2 }}>
              <Typography variant="h6">Financial Summary</Typography>
              <Box sx={{ mt: 2 }}>
                <Grid container spacing={2}>
                  <Grid item xs={12} sm={6} md={3}>
                    <Typography variant="subtitle2">Total Bills</Typography>
                    <Typography color="error" variant="h5">${totalBills.toFixed(2)}</Typography>
                    <Typography variant="caption" color="text.secondary">Monthly Expenses</Typography>
                  </Grid>
                  <Grid item xs={12} sm={6} md={3}>
                    <Typography variant="subtitle2">Current Income</Typography>
                    <Typography color="primary" variant="h5">${budget.income.toFixed(2)}</Typography>
                    <Typography variant="caption" color="text.secondary">Monthly Income</Typography>
                  </Grid>
                  <Grid item xs={12} sm={6} md={3}>
                    <Typography variant="subtitle2">Bank Balance</Typography>
                    <Typography variant="h5">${budget.balance.toFixed(2)}</Typography>
                    <Typography variant="caption" color="text.secondary">Current Balance</Typography>
                  </Grid>
                  <Grid item xs={12} sm={6} md={3}>
                    <Typography variant="subtitle2">Remaining Balance</Typography>
                    <Typography color={remaining >= 0 ? "success.main" : "error.main"} variant="h5">
                      ${remaining.toFixed(2)}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">After Bills</Typography>
                  </Grid>
                </Grid>
              </Box>
            </Paper>
          </Grid>
        </Grid>
      </Container>
    </ThemeProvider>
  );
};

export default App;
