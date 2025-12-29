import {
  VStack,
  Heading,
  Button,
  Card,
  CardBody,
  CardHeader,
  Text,
  SimpleGrid,
  Box,
} from '@chakra-ui/react';

export default function Dashboard() {
  return (
    <VStack spacing={8} align="stretch">
      <Box>
        <Heading as="h1" size="2xl" mb={2}>
          Portfolio Recommendation System
        </Heading>
        <Text fontSize="lg" color="gray.600">
          AI-powered investment suggestions using machine learning
        </Text>
      </Box>

      <SimpleGrid columns={{ base: 1, md: 3 }} spacing={6}>
        <Card>
          <CardHeader>
            <Heading size="md">Create Portfolio</Heading>
          </CardHeader>
          <CardBody>
            <Text mb={4}>
              Start by creating your investment portfolio with your current assets.
            </Text>
            <Button colorScheme="blue" width="100%">
              Create Portfolio
            </Button>
          </CardBody>
        </Card>

        <Card>
          <CardHeader>
            <Heading size="md">View Assets</Heading>
          </CardHeader>
          <CardBody>
            <Text mb={4}>
              View and manage your current investment holdings and allocations.
            </Text>
            <Button colorScheme="blue" width="100%">
              View Portfolio
            </Button>
          </CardBody>
        </Card>

        <Card>
          <CardHeader>
            <Heading size="md">Get Recommendations</Heading>
          </CardHeader>
          <CardBody>
            <Text mb={4}>
              Receive ML-powered recommendations to optimize your portfolio allocation.
            </Text>
            <Button colorScheme="green" width="100%">
              Generate Recommendations
            </Button>
          </CardBody>
        </Card>
      </SimpleGrid>
    </VStack>
  );
}
