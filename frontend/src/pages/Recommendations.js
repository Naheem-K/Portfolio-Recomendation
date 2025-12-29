import { useState } from 'react';
import {
  VStack,
  Heading,
  Card,
  CardBody,
  CardHeader,
  Button,
  Table,
  Thead,
  Tbody,
  Tr,
  Th,
  Td,
  Text,
  Box,
} from '@chakra-ui/react';

export default function Recommendations() {
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleGenerateRecommendations = async () => {
    setLoading(true);
    try {
      // Call API to generate recommendations
      console.log('Generating recommendations...');
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <VStack spacing={6} align="stretch">
      <Heading as="h2" size="xl">
        Portfolio Recommendations
      </Heading>

      <Button
        colorScheme="green"
        onClick={handleGenerateRecommendations}
        isLoading={loading}
        width="200px"
      >
        Generate Recommendations
      </Button>

      {recommendations.length > 0 ? (
        <Card>
          <CardHeader>
            <Heading size="md">AI-Generated Recommendations</Heading>
          </CardHeader>
          <CardBody>
            <Table variant="simple">
              <Thead>
                <Tr>
                  <Th>Asset</Th>
                  <Th>Symbol</Th>
                  <Th>Recommended %</Th>
                  <Th>Confidence</Th>
                  <Th>Reason</Th>
                </Tr>
              </Thead>
              <Tbody>
                {recommendations.map((rec) => (
                  <Tr key={rec.id}>
                    <Td>{rec.asset_name}</Td>
                    <Td>{rec.asset_symbol}</Td>
                    <Td>{rec.recommended_allocation}%</Td>
                    <Td>{(rec.confidence_score * 100).toFixed(1)}%</Td>
                    <Td>{rec.reason}</Td>
                  </Tr>
                ))}
              </Tbody>
            </Table>
          </CardBody>
        </Card>
      ) : (
        <Card>
          <CardBody>
            <Text textAlign="center" color="gray.600">
              No recommendations yet. Click "Generate Recommendations" to get started.
            </Text>
          </CardBody>
        </Card>
      )}
    </VStack>
  );
}
