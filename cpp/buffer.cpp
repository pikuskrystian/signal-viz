#include "buffer.h"
#include <algorithm>

RingBuffer::RingBuffer(size_t capacity) : capacity_(capacity), buffer_(capacity) {}

void RingBuffer::push(const std::vector<double>& data) {
    std::lock_guard<std::mutex> lock(mutex_);
    for (double val : data) {
        buffer_[head_] = val;
        head_ = (head_ + 1) % capacity_;
        if (count_ < capacity_) ++count_;
    }
}

void RingBuffer::push(double value) {
    std::lock_guard<std::mutex> lock(mutex_);
    buffer_[head_] = value;
    head_ = (head_ + 1) % capacity_;
    if (count_ < capacity_) ++count_;
}

std::vector<double> RingBuffer::getLatest(size_t count) const {
    std::lock_guard<std::mutex> lock(mutex_);
    size_t actualCount = std::min(count, count_);
    std::vector<double> result(actualCount);
    
    for (size_t i = 0; i < actualCount; ++i) {
        size_t idx = (head_ + capacity_ - actualCount + i) % capacity_;
        result[i] = buffer_[idx];
    }
    return result;
}

std::vector<double> RingBuffer::getAll() const {
    return getLatest(count_);
}

void RingBuffer::clear() {
    std::lock_guard<std::mutex> lock(mutex_);
    head_ = 0;
    count_ = 0;
}

size_t RingBuffer::size() const {
    std::lock_guard<std::mutex> lock(mutex_);
    return count_;
}
