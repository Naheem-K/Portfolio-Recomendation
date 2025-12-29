import { useState } from 'react';
import {
  VStack,
  Heading,
  Card,
  CardBody,
  CardHeader,
  Input,
  Button,
  SimpleGrid,
  Text,
  Box,
  FormControl,
  FormLabel,
  Select,
} from '@chakra-ui/react';

export default function Portfolio() {
  const [portfolio, setPortfolio] = useState({
    name: '',
    risk_tolerance: 'medium',
    investment_horizon: 'long',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setPortfolio((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    // Call API to create portfolio
    console.log('Creating portfolio:', portfolio);
  };

  return (
    <VStack spacing={6} align="stretch">
      <Heading as="h2" size="xl">
        My Portfolio
      </Heading>

      <Card>
        <CardHeader>
          <Heading size="md">Create New Portfolio</Heading>
        </CardHeader>
        <CardBody>
          <form onSubmit={handleSubmit}>
            <VStack spacing={4}>
              <FormControl>
                <FormLabel>Portfolio Name</FormLabel>
                <Input
                  type="text"
                  name="name"
                  placeholder="e.g., Long-term Growth"
                  value={portfolio.name}
                  onChange={handleChange}
                />
              </FormControl>

              <FormControl>
                <FormLabel>Risk Tolerance</FormLabel>
                <Select
                  name="risk_tolerance"
                  value={portfolio.risk_tolerance}
                  onChange={handleChange}
                >
                  <option value="low">Low (Conservative)</option>
                  <option value="medium">Medium (Balanced)</option>
                  <option value="high">High (Aggressive)</option>
                </Select>
              </FormControl>

              <FormControl>
                <FormLabel>Investment Horizon</FormLabel>
                <Select
                  name="investment_horizon"
                  value={portfolio.investment_horizon}
                  onChange={handleChange}
                >
                  <option value="short">Short-term (1-3 years)</option>
                  <option value="medium">Medium-term (3-7 years)</option>
                  <option value="long">Long-term (7+ years)</option>
                </Select>
              </FormControl>

              <Button colorScheme="blue" width="100%" type="submit">
                Create Portfolio
              </Button>
            </VStack>
          </form>
        </CardBody>
      </Card>
    </VStack>
  );
}
